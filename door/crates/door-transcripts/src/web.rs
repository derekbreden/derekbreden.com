//! Server-rendered HTML pages and dynamic XML sitemap for public AI transcripts.
//!
//! Every session in the scrubbed SQLite archive gets a permanent, crawlable HTML page under
//! `/transcripts/s/{runtime}/{id}`, linked from `/transcripts/archive/`, `/transcripts/repo/{repo}/`,
//! and `/transcripts/sitemap.xml` so search engines and visitors without JavaScript can read the
//! entire archive directly.

use std::fmt::Write as _;
use std::io::Write as _;
use std::sync::Arc;

use axum::extract::{Path, Query, State};
use axum::http::header::{
    ACCEPT_ENCODING, CACHE_CONTROL, CONTENT_ENCODING, CONTENT_TYPE, ETAG, IF_NONE_MATCH, LOCATION,
    RETRY_AFTER, VARY, X_CONTENT_TYPE_OPTIONS,
};
use axum::http::{HeaderMap, HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use bytes::Bytes;
use percent_encoding::{AsciiSet, NON_ALPHANUMERIC, utf8_percent_encode};
use serde::Deserialize;

use crate::Transcripts;
use crate::query::{
    ArchivePage, SessionResponse, SessionSummary, SessionTurn, SitemapData, fetch_archive_page,
    fetch_session, fetch_sitemap_data,
};
use crate::sync::{CachedXml, LiveDb};

/// Turns rendered per page on standalone transcript pages. Nearly all sessions fit on page 1;
/// only the longest multi-hundred-turn transcripts paginate.
pub(crate) const SESSION_PAGE_TURNS: usize = 400;
/// Sessions listed per browse page on `/transcripts/archive/` and `/transcripts/repo/{repo}/`.
const ARCHIVE_PAGE_SIZE: usize = 100;
/// Sitemaps protocol caps a single `<urlset>` at 50,000 URLs.
const MAX_SITEMAP_URLS: usize = 50_000;
/// Do not gzip tiny responses where framing overhead outweighs savings.
const GZIP_MIN_BYTES: usize = 512;

/// RFC 3986 unreserved characters (`A-Z a-z 0-9 - _ . ~`) stay literal; everything else in a
/// single path segment is percent-encoded so URLs match `app.js` byte-for-byte and never hold
/// raw spaces, quotes, apostrophes, `?`, `#`, or `&`.
const SEGMENT_ENCODE: &AsciiSet = &NON_ALPHANUMERIC
    .remove(b'-')
    .remove(b'_')
    .remove(b'.')
    .remove(b'~');

/// Encodes a SQLite session ID (`{runtime}:{rest}`) into its canonical path under `/transcripts/s/`.
pub(crate) fn session_url_path(id: &str) -> String {
    let mut out = String::from("/transcripts/s/");
    match id.split_once(':') {
        Some((runtime, rest)) => {
            out.extend(utf8_percent_encode(runtime, SEGMENT_ENCODE));
            for segment in rest.split('/') {
                out.push('/');
                out.extend(utf8_percent_encode(segment, SEGMENT_ENCODE));
            }
        }
        None => {
            out.extend(utf8_percent_encode(id, SEGMENT_ENCODE));
        }
    }
    out
}

/// Encodes a repository name into its canonical directory path `/transcripts/repo/{repo}/`.
pub(crate) fn repo_url_path(repo: &str) -> String {
    format!(
        "/transcripts/repo/{}/",
        utf8_percent_encode(repo, SEGMENT_ENCODE)
    )
}

/// Decodes route segments `(runtime, rest)` into a SQLite session ID, rejecting hostile paths.
fn decode_session_id(runtime: &str, rest: &str) -> Option<String> {
    if runtime.is_empty()
        || runtime.len() > 32
        || !runtime
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || b == b'-' || b == b'_')
    {
        return None;
    }
    if rest.is_empty() || rest.contains('\0') || rest.contains('\\') {
        return None;
    }
    if rest.split('/').any(|seg| seg.is_empty() || seg == "." || seg == "..") {
        return None;
    }
    let id = format!("{runtime}:{rest}");
    if id.len() > 200 {
        return None;
    }
    Some(id)
}

fn html_escape(s: &str) -> String {
    let mut out = String::with_capacity(s.len());
    for c in s.chars() {
        match c {
            '&' => out.push_str("&amp;"),
            '<' => out.push_str("&lt;"),
            '>' => out.push_str("&gt;"),
            '"' => out.push_str("&quot;"),
            '\'' => out.push_str("&#39;"),
            other => out.push(other),
        }
    }
    out
}

fn xml_escape(s: &str) -> String {
    let mut out = String::with_capacity(s.len());
    for c in s.chars() {
        match c {
            '&' => out.push_str("&amp;"),
            '<' => out.push_str("&lt;"),
            '>' => out.push_str("&gt;"),
            '"' => out.push_str("&quot;"),
            '\'' => out.push_str("&apos;"),
            other => out.push(other),
        }
    }
    out
}

/// Escapes JSON for safe embedding inside `<script type="application/ld+json">`.
fn json_ld_safe(value: &serde_json::Value) -> String {
    serde_json::to_string(value)
        .unwrap_or_else(|_| "{}".to_string())
        .replace('<', "\\u003c")
        .replace('>', "\\u003e")
        .replace('&', "\\u0026")
}

fn fmt_num(n: i64) -> String {
    let negative = n < 0;
    let digits = n.unsigned_abs().to_string();
    let mut out = String::with_capacity(digits.len() + digits.len() / 3 + usize::from(negative));
    if negative {
        out.push('-');
    }
    let len = digits.len();
    for (i, ch) in digits.chars().enumerate() {
        if i > 0 && (len - i).is_multiple_of(3) {
            out.push(',');
        }
        out.push(ch);
    }
    out
}

fn fmt_hour(h: i64) -> String {
    match h {
        0 => "12 AM".to_string(),
        12 => "12 PM".to_string(),
        1..=11 => format!("{h} AM"),
        13..=23 => format!("{} PM", h - 12),
        _ => String::new(),
    }
}

/// Extracts `YYYY-MM-DD` from an ISO-8601 timestamp when present and valid ASCII.
fn iso_date(ts: &str) -> &str {
    match ts.as_bytes() {
        [y0, y1, y2, y3, b'-', m0, m1, b'-', d0, d1, ..]
            if [y0, y1, y2, y3, m0, m1, d0, d1]
                .iter()
                .all(|b| b.is_ascii_digit()) =>
        {
            &ts[..10]
        }
        _ => "",
    }
}

// The clock beside each message and the interactive reader both use Lincoln time.
// Keep the original timestamps for machine-readable metadata and sitemap dates.
fn central_date(ts: &str) -> String {
    ts.parse::<jiff::Timestamp>()
        .and_then(|instant| instant.in_tz("America/Chicago"))
        .map(|local| local.date().to_string())
        .unwrap_or_else(|_| iso_date(ts).to_owned())
}

fn accepts_gzip(headers: &HeaderMap) -> bool {
    headers
        .get_all(ACCEPT_ENCODING)
        .iter()
        .filter_map(|v| v.to_str().ok())
        .flat_map(|v| v.split(','))
        .any(|item| {
            let mut parts = item.split(';');
            let coding = parts.next().unwrap_or("").trim();
            let refused =
                parts.any(|p| matches!(p.trim(), "q=0" | "q=0.0" | "q=0.00" | "q=0.000"));
            (coding.eq_ignore_ascii_case("gzip") || coding.eq_ignore_ascii_case("x-gzip"))
                && !refused
        })
}

fn matches_etag(headers: &HeaderMap, etag: &HeaderValue) -> bool {
    let Ok(ours) = etag.to_str() else {
        return false;
    };
    let ours = ours.strip_prefix("W/").unwrap_or(ours);
    headers
        .get_all(IF_NONE_MATCH)
        .iter()
        .filter_map(|v| v.to_str().ok())
        .flat_map(|v| v.split(','))
        .any(|tag| {
            let tag = tag.trim();
            tag == "*" || tag.strip_prefix("W/").unwrap_or(tag) == ours
        })
}

fn gzip_bytes(raw: &[u8]) -> Option<Bytes> {
    if raw.len() < GZIP_MIN_BYTES {
        return None;
    }
    let mut enc = flate2::write::GzEncoder::new(Vec::new(), flate2::Compression::fast());
    enc.write_all(raw).ok()?;
    let packed = enc.finish().ok()?;
    if packed.len() < raw.len() {
        Some(Bytes::from(packed))
    } else {
        None
    }
}

fn cached_response(
    req_headers: &HeaderMap,
    content_type: &'static str,
    cache_control: &'static str,
    etag: HeaderValue,
    plain: Bytes,
    precompressed_gzip: Option<Bytes>,
) -> Response {
    if matches_etag(req_headers, &etag) {
        let mut resp = StatusCode::NOT_MODIFIED.into_response();
        let h = resp.headers_mut();
        h.insert(ETAG, etag);
        h.insert(CACHE_CONTROL, HeaderValue::from_static(cache_control));
        h.insert(VARY, HeaderValue::from_static("Accept-Encoding"));
        return resp;
    }

    let wants_gzip = accepts_gzip(req_headers);
    let gz = if wants_gzip {
        precompressed_gzip.or_else(|| gzip_bytes(&plain))
    } else {
        None
    };

    let (body, encoded) = match gz {
        Some(packed) => (packed, true),
        None => (plain, false),
    };

    let mut resp = (StatusCode::OK, body).into_response();
    let h = resp.headers_mut();
    h.insert(CONTENT_TYPE, HeaderValue::from_static(content_type));
    h.insert(
        X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    h.insert(CACHE_CONTROL, HeaderValue::from_static(cache_control));
    h.insert(ETAG, etag);
    h.insert(VARY, HeaderValue::from_static("Accept-Encoding"));
    if encoded {
        h.insert(CONTENT_ENCODING, HeaderValue::from_static("gzip"));
    }
    resp
}

fn make_etag(tag: &str) -> HeaderValue {
    HeaderValue::from_str(&format!("\"{tag}\""))
        .unwrap_or_else(|_| HeaderValue::from_static("\"t\""))
}

fn permanent_redirect(location: &str) -> Response {
    let mut resp = StatusCode::MOVED_PERMANENTLY.into_response();
    if let Ok(val) = HeaderValue::from_str(location) {
        resp.headers_mut().insert(LOCATION, val);
    }
    resp
}

fn unavailable_html() -> Response {
    let mut resp = (
        StatusCode::SERVICE_UNAVAILABLE,
        "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\"><title>Syncing · Transcripts</title><p>Transcript archive is syncing — try again in a moment.</p></html>\n",
    )
        .into_response();
    let h = resp.headers_mut();
    h.insert(
        CONTENT_TYPE,
        HeaderValue::from_static("text/html; charset=utf-8"),
    );
    h.insert(RETRY_AFTER, HeaderValue::from_static("5"));
    h.insert(CACHE_CONTROL, HeaderValue::from_static("no-store"));
    resp
}

fn not_found_html(base_url: &str, html_insert: Option<&str>) -> Response {
    let _ = base_url;
    let insert = html_insert.unwrap_or("");
    let body = format!(
        r#"<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Not found · Transcripts · Derek Bredensteiner</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/transcripts/style.css">
</head>
<body>
<main class="wrap doc-wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">derekbreden.com</a> <span aria-hidden="true">/</span> <a href="/transcripts/">Transcripts</a></nav>
  <section class="doc-card">
    <h1>Transcript not found</h1>
    <p class="doc-sub">This transcript is not in the public archive.</p>
    <p class="doc-links"><a class="rel-link" href="/transcripts/">Search transcripts</a> <a class="rel-link" href="/transcripts/archive/">Browse archive</a></p>
  </section>
</main>
{insert}</body>
</html>
"#
    );
    let mut resp = (StatusCode::NOT_FOUND, body).into_response();
    let h = resp.headers_mut();
    h.insert(
        CONTENT_TYPE,
        HeaderValue::from_static("text/html; charset=utf-8"),
    );
    h.insert(
        X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    h.insert(CACHE_CONTROL, HeaderValue::from_static("public, max-age=60"));
    resp
}

fn strip_code_fences(text: &str) -> String {
    let mut out = String::with_capacity(text.len().min(512));
    for (idx, part) in text.split("```").enumerate() {
        if idx % 2 == 0 {
            out.push_str(part);
            out.push(' ');
        }
    }
    out
}

fn excerpt_description(session: &SessionSummary, turns: &[SessionTurn], page: usize) -> String {
    let source = turns
        .iter()
        .find(|t| t.is_human && !t.text.trim().is_empty())
        .or_else(|| turns.iter().find(|t| !t.text.trim().is_empty()));

    let mut snippet = String::new();
    if let Some(turn) = source {
        let prose = strip_code_fences(&turn.text);
        let cleaned = prose.trim_start();
        let cleaned = cleaned.strip_prefix("@[Quote]").unwrap_or(cleaned);
        for word in cleaned.split_whitespace() {
            if !snippet.is_empty() {
                if snippet.len() + 1 + word.len() > 152 {
                    snippet.push('…');
                    break;
                }
                snippet.push(' ');
            } else if word.len() > 152 {
                snippet.extend(word.chars().take(150));
                snippet.push('…');
                break;
            }
            snippet.push_str(word);
        }
    }

    let summary = format!(
        "{} ({}, {} turns) — Derek Bredensteiner’s conversations with AI, filed under {}.",
        session.title,
        session.runtime,
        fmt_num(session.turn_count),
        session.repo
    );

    if snippet.len() >= 48 {
        if page > 1 {
            format!("Page {page}: {snippet}")
        } else {
            snippet
        }
    } else if page > 1 {
        format!("Page {page} of {summary}")
    } else {
        summary
    }
}

/// Keep the transcript verbatim, including Markdown punctuation. Only the visible
/// HTTPS address of a citation is clickable, never a label chosen by the speaker.
fn render_prose(out: &mut String, text: &str) {
    let mut parts = text.split("](https://");
    if let Some(first) = parts.next() {
        out.push_str(&html_escape(first));
    }
    for part in parts {
        out.push_str("](");
        if let Some((dest, tail)) = part.split_once(')')
            && !dest.contains(['(', '[', ']', '<', '>', '"', '\'', '`', '\\'])
            && !dest.chars().any(|c| c.is_whitespace() || c.is_control())
            && let Some(host) = dest.split(['/', '?', '#']).next()
            && host.contains('.')
            && host.bytes().all(|c| c.is_ascii_alphanumeric() || matches!(c, b'-' | b'.'))
        {
            let addr = html_escape(dest);
            let _ = write!(out, r#"<a href="https://{addr}" rel="nofollow noreferrer">https://{addr}</a>)"#);
            out.push_str(&html_escape(tail));
        } else {
            out.push_str("https://");
            out.push_str(&html_escape(part));
        }
    }
}

/// Renders turn body with fenced code blocks as `<pre><code>` and strictly HTML-escaped text.
fn render_message_body(out: &mut String, text: &str) {
    let mut in_code = false;
    let mut rest = text;
    while let Some(pos) = rest.find("```") {
        let chunk = &rest[..pos];
        if !chunk.is_empty() {
            if in_code {
                let code = strip_fence_lang(chunk).trim_end_matches('\n');
                out.push_str("<pre><code>");
                out.push_str(&html_escape(code));
                out.push_str("</code></pre>");
            } else {
                render_prose(out, chunk);
            }
        }
        in_code = !in_code;
        rest = &rest[pos + 3..];
    }
    if !rest.is_empty() {
        if in_code {
            let code = strip_fence_lang(rest).trim_end_matches('\n');
            out.push_str("<pre><code>");
            out.push_str(&html_escape(code));
            out.push_str("</code></pre>");
        } else {
            render_prose(out, rest);
        }
    }
}

fn strip_fence_lang(chunk: &str) -> &str {
    if let Some(nl) = chunk.find('\n') {
        let head = &chunk[..nl];
        if head
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || matches!(b, b'_' | b'-' | b'+' | b'.' | b'#'))
            && head.len() <= 32
        {
            return &chunk[nl + 1..];
        }
    }
    chunk
}

fn render_top_header(out: &mut String) {
    out.push_str(
        r##"<a class="skip" href="#content">Skip to content</a>
<header class="band doc-band">
  <div class="front">
    <div class="brand-word"><a href="/transcripts/" aria-label="Transcripts"><span aria-hidden="true">T</span><span aria-hidden="true">R</span><span aria-hidden="true">A</span><span aria-hidden="true">N</span><span aria-hidden="true">S</span><span aria-hidden="true">C</span><span aria-hidden="true">R</span><span aria-hidden="true">I</span><span aria-hidden="true">P</span><span aria-hidden="true">T</span><span aria-hidden="true">S</span></a></div>
    <form class="search" action="/transcripts/" method="get" role="search" aria-label="Search transcripts">
      <label class="sr" for="q">Search transcripts</label>
      <input id="q" name="q" type="search" placeholder="Search all transcripts…" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search">
      <div class="go"><button type="submit" class="key">SEARCH</button></div>
    </form>
  </div>
</header>
"##,
    );
}

fn render_footer(out: &mut String, built_at: &str) {
    let updated = central_date(built_at);
    out.push_str("<footer class=\"site-foot\">\n  <a href=\"/\">derekbreden.com</a>\n  <a href=\"/transcripts/\">Search</a>\n  <a href=\"/transcripts/archive/\">Browse all</a>\n");
    if !updated.is_empty() {
        let _ = writeln!(out, "  <span>Updated {}</span>", html_escape(&updated));
    }
    out.push_str("  <a href=\"/-/privacy\">Privacy</a>\n  <a href=\"#top\">Top ↑</a>\n</footer>\n");
}

fn page_href(base_path: &str, page: usize) -> String {
    if page <= 1 {
        base_path.to_string()
    } else {
        format!("{base_path}?page={page}")
    }
}

pub(crate) fn turn_path(id: &str, seq: i64, position: usize) -> String {
    let path = page_href(&session_url_path(id), 1 + position / SESSION_PAGE_TURNS);
    format!("{path}#turn-{seq}")
}

fn render_pager(out: &mut String, base_path: &str, page: usize, total_pages: usize) {
    if total_pages <= 1 {
        return;
    }
    out.push_str("<nav class=\"pager\" aria-label=\"Pagination\">\n");
    if page > 1 {
        let _ = writeln!(
            out,
            "  <a class=\"btn-more\" rel=\"prev\" href=\"{}\">← PREVIOUS</a>",
            html_escape(&page_href(base_path, page - 1))
        );
    }
    let _ = writeln!(
        out,
        "  <span class=\"pager-info\">Page {} of {}</span>",
        page, total_pages
    );
    if page < total_pages {
        let _ = writeln!(
            out,
            "  <a class=\"btn-more\" rel=\"next\" href=\"{}\">NEXT →</a>",
            html_escape(&page_href(base_path, page + 1))
        );
    }
    out.push_str("</nav>\n");
}

fn render_session_html(
    base_url: &str,
    html_insert: Option<&str>,
    db: &LiveDb,
    data: &SessionResponse,
    page: usize,
    total_pages: usize,
) -> String {
    let s = &data.session;
    let base_path = session_url_path(&s.id);
    let canonical_path = page_href(&base_path, page);
    let canonical_url = format!("{base_url}{canonical_path}");
    let repo_path = repo_url_path(&s.repo);
    let repo_url = format!("{base_url}{repo_path}");

    let title_text = if total_pages > 1 && page > 1 {
        format!(
            "{} (Page {} of {}) · {} · Transcripts · Derek Bredensteiner",
            s.title, page, total_pages, s.repo
        )
    } else {
        format!("{} · {} · Transcripts · Derek Bredensteiner", s.title, s.repo)
    };
    let desc = excerpt_description(s, &data.turns, page);

    let json_ld = serde_json::json!({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Derek Bredensteiner",
                        "item": format!("{base_url}/")
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Transcripts",
                        "item": format!("{base_url}/transcripts/")
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": s.repo,
                        "item": repo_url
                    },
                    {
                        "@type": "ListItem",
                        "position": 4,
                        "name": s.title,
                        "item": canonical_url
                    }
                ]
            },
            {
                "@type": "Article",
                "headline": s.title,
                "description": desc,
                "url": canonical_url,
                "datePublished": s.started_at,
                "dateModified": if s.ended_at.is_empty() { &s.started_at } else { &s.ended_at },
                "articleSection": s.repo,
                "author": {
                    "@type": "Person",
                    "name": "Derek Bredensteiner",
                    "url": format!("{base_url}/")
                },
                "isPartOf": {
                    "@type": "CollectionPage",
                    "name": "Derek Bredensteiner AI Transcripts",
                    "url": format!("{base_url}/transcripts/")
                }
            }
        ]
    });

    let mut out = String::with_capacity(8192 + data.turns.len() * 512);
    out.push_str("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n");
    out.push_str("<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n");
    let _ = writeln!(out, "<title>{}</title>", html_escape(&title_text));
    let _ = writeln!(
        out,
        "<meta name=\"description\" content=\"{}\">",
        html_escape(&desc)
    );
    let _ = writeln!(
        out,
        "<link rel=\"canonical\" href=\"{}\">",
        html_escape(&canonical_url)
    );
    if page > 1 {
        let prev = format!("{base_url}{}", page_href(&base_path, page - 1));
        let _ = writeln!(out, "<link rel=\"prev\" href=\"{}\">", html_escape(&prev));
    }
    if page < total_pages {
        let next = format!("{base_url}{}", page_href(&base_path, page + 1));
        let _ = writeln!(out, "<link rel=\"next\" href=\"{}\">", html_escape(&next));
    }
    let _ = writeln!(out, "<meta property=\"og:site_name\" content=\"Derek Bredensteiner\">");
    let _ = writeln!(out, "<meta property=\"og:type\" content=\"article\">");
    let _ = writeln!(
        out,
        "<meta property=\"og:title\" content=\"{}\">",
        html_escape(&s.title)
    );
    let _ = writeln!(
        out,
        "<meta property=\"og:description\" content=\"{}\">",
        html_escape(&desc)
    );
    let _ = writeln!(
        out,
        "<meta property=\"og:url\" content=\"{}\">",
        html_escape(&canonical_url)
    );
    out.push_str("<meta name=\"theme-color\" content=\"#fcfbf7\" media=\"(prefers-color-scheme: light)\">\n");
    out.push_str("<meta name=\"theme-color\" content=\"#181815\" media=\"(prefers-color-scheme: dark)\">\n");
    out.push_str("<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/workshop.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/plex-sans.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/plex-mono.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"stylesheet\" href=\"/transcripts/style.css\">\n");
    let _ = writeln!(
        out,
        "<script type=\"application/ld+json\">{}</script>",
        json_ld_safe(&json_ld)
    );
    out.push_str("</head>\n<body id=\"top\" class=\"doc-page\">\n");

    render_top_header(&mut out);

    out.push_str("<main id=\"content\" class=\"wrap doc-wrap\">\n");
    let _ = writeln!(
        out,
        "  <nav class=\"crumbs\" aria-label=\"Breadcrumb\"><a href=\"/\">derekbreden.com</a> <span aria-hidden=\"true\">/</span> <a href=\"/transcripts/\">Transcripts</a> <span aria-hidden=\"true\">/</span> <a href=\"{}\">{}</a></nav>",
        html_escape(&repo_path),
        html_escape(&s.repo)
    );

    out.push_str("  <header class=\"doc-head\">\n");
    out.push_str("    <div class=\"reader-badges\">");
    let _ = write!(
        out,
        "<a href=\"{}\">{}</a>",
        html_escape(&repo_path),
        html_escape(&s.repo)
    );
    let _ = write!(out, "<span>{}</span>", html_escape(&s.runtime));
    if s.is_subagent {
        out.push_str("<span>subagent</span>");
    }
    let started_day = central_date(&s.started_at);
    if !started_day.is_empty() {
        let _ = write!(
            out,
            "<time datetime=\"{}\">{}</time>",
            html_escape(&s.started_at),
            html_escape(&started_day)
        );
    }
    if !s.model.is_empty() {
        let _ = write!(out, "<span>{}</span>", html_escape(&s.model));
    }
    let _ = write!(
        out,
        "<span>{} {}</span>",
        fmt_num(s.turn_count),
        if s.turn_count == 1 { "turn" } else { "turns" }
    );
    let total_words = s.user_words.saturating_add(s.assistant_words);
    if total_words > 0 {
        let _ = write!(out, "<span>{} words</span>", fmt_num(total_words));
    }
    out.push_str("</div>\n");
    let _ = writeln!(out, "    <h1>{}</h1>", html_escape(&s.title));
    out.push_str("  </header>\n");

    if data.parent.is_some() || !data.children.is_empty() {
        out.push_str("  <nav class=\"reader-rel doc-rel\" aria-label=\"Related transcripts\">\n");
        if let Some(parent) = &data.parent {
            let href = session_url_path(&parent.id);
            let _ = writeln!(
                out,
                "    <span>Parent:</span> <a class=\"rel-link\" href=\"{}\">↑ {}</a>",
                html_escape(&href),
                html_escape(&parent.title)
            );
        }
        if !data.children.is_empty() {
            let _ = writeln!(out, "    <span>Subagents ({}):</span>", data.children.len());
            for child in &data.children {
                let href = session_url_path(&child.id);
                let _ = writeln!(
                    out,
                    "    <a class=\"rel-link\" href=\"{}\">{}</a>",
                    html_escape(&href),
                    html_escape(&child.title)
                );
            }
        }
        out.push_str("  </nav>\n");
    }

    if total_pages > 1 {
        render_pager(&mut out, &base_path, page, total_pages);
    }

    out.push_str("  <section class=\"turns doc-turns\" aria-label=\"Conversation\">\n");
    for turn in &data.turns {
        let cls = if turn.is_human { "msg human" } else { "msg" };
        let role_label = if turn.is_human {
            "Derek".to_string()
        } else if turn.role == "assistant" {
            if s.runtime.is_empty() {
                "AI".to_string()
            } else {
                s.runtime.clone()
            }
        } else {
            turn.origin.replace('_', " ")
        };
        let _ = writeln!(out, "    <article class=\"{cls}\" id=\"turn-{}\">", turn.seq);
        out.push_str("      <div class=\"msg-head\">");
        let _ = write!(
            out,
            "<span class=\"msg-role\">{}</span>",
            html_escape(&role_label)
        );
        let _ = write!(
            out,
            "<a class=\"msg-anchor\" href=\"#turn-{}\">#{}",
            turn.seq, turn.seq
        );
        let day = central_date(&turn.timestamp);
        if !day.is_empty() {
            let _ = write!(out, " · {}", html_escape(&day));
        }
        if let Some(hr) = turn.hour_ct {
            let formatted = fmt_hour(hr);
            if !formatted.is_empty() {
                let _ = write!(out, " {formatted}");
            }
        }
        out.push_str("</a></div>\n      <div class=\"msg-text\">");
        if s.runtime == "all-ears" && turn.origin == "recording" {
            if let Some(src) = db.recordings.player_path(&turn.text) {
                let _ = write!(
                    out,
                    r#"<audio controls preload="none" aria-label="Question recording" src="{src}"></audio> <a href="{src}">Open recording</a>"#
                );
            } else {
                out.push_str(&html_escape(&turn.text));
            }
        } else {
            render_message_body(&mut out, &turn.text);
        }
        out.push_str("</div>\n    </article>\n");
    }
    out.push_str("  </section>\n");

    if total_pages > 1 {
        render_pager(&mut out, &base_path, page, total_pages);
    }

    out.push_str("</main>\n");
    render_footer(&mut out, &db.built_at);
    if let Some(insert) = html_insert {
        out.push_str(insert);
        out.push('\n');
    }
    out.push_str("</body>\n</html>\n");
    out
}

fn render_archive_html(
    base_url: &str,
    html_insert: Option<&str>,
    archive: &ArchivePage,
) -> String {
    let base_path = match &archive.repo {
        Some(repo) => repo_url_path(repo),
        None => "/transcripts/archive/".to_string(),
    };
    let canonical_path = page_href(&base_path, archive.page);
    let canonical_url = format!("{base_url}{canonical_path}");

    let heading = match &archive.repo {
        Some(repo) => format!("{repo} transcripts"),
        None => "All public transcripts".to_string(),
    };
    let title_text = if archive.page > 1 {
        format!(
            "{heading} (Page {} of {}) · Transcripts · Derek Bredensteiner",
            archive.page, archive.total_pages
        )
    } else {
        format!("{heading} · Transcripts · Derek Bredensteiner")
    };
    let desc = match &archive.repo {
        Some(repo) => format!(
            "Browse {} of Derek Bredensteiner’s conversations with AI filed under {repo}.",
            fmt_num(archive.total_sessions as i64)
        ),
        None => format!(
            "Browse all {} conversations between Derek Bredensteiner and AI, including the helpers they called on.",
            fmt_num(archive.total_sessions as i64)
        ),
    };

    let mut crumbs = vec![
        serde_json::json!({
            "@type": "ListItem",
            "position": 1,
            "name": "Derek Bredensteiner",
            "item": format!("{base_url}/")
        }),
        serde_json::json!({
            "@type": "ListItem",
            "position": 2,
            "name": "Transcripts",
            "item": format!("{base_url}/transcripts/")
        }),
        serde_json::json!({
            "@type": "ListItem",
            "position": 3,
            "name": "Archive",
            "item": format!("{base_url}/transcripts/archive/")
        }),
    ];
    if let Some(repo) = &archive.repo {
        crumbs.push(serde_json::json!({
            "@type": "ListItem",
            "position": 4,
            "name": repo,
            "item": format!("{base_url}{base_path}")
        }));
    }
    let json_ld = serde_json::json!({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": crumbs
    });

    let mut out = String::with_capacity(8192 + archive.items.len() * 256);
    out.push_str("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n");
    out.push_str("<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n");
    let _ = writeln!(out, "<title>{}</title>", html_escape(&title_text));
    let _ = writeln!(
        out,
        "<meta name=\"description\" content=\"{}\">",
        html_escape(&desc)
    );
    let _ = writeln!(
        out,
        "<link rel=\"canonical\" href=\"{}\">",
        html_escape(&canonical_url)
    );
    if archive.page > 1 {
        let prev = format!("{base_url}{}", page_href(&base_path, archive.page - 1));
        let _ = writeln!(out, "<link rel=\"prev\" href=\"{}\">", html_escape(&prev));
    }
    if archive.page < archive.total_pages {
        let next = format!("{base_url}{}", page_href(&base_path, archive.page + 1));
        let _ = writeln!(out, "<link rel=\"next\" href=\"{}\">", html_escape(&next));
    }
    out.push_str("<meta property=\"og:site_name\" content=\"Derek Bredensteiner\">\n");
    out.push_str("<meta property=\"og:type\" content=\"website\">\n");
    let _ = writeln!(
        out,
        "<meta property=\"og:title\" content=\"{}\">",
        html_escape(&heading)
    );
    let _ = writeln!(
        out,
        "<meta property=\"og:description\" content=\"{}\">",
        html_escape(&desc)
    );
    let _ = writeln!(
        out,
        "<meta property=\"og:url\" content=\"{}\">",
        html_escape(&canonical_url)
    );
    out.push_str("<meta name=\"theme-color\" content=\"#fcfbf7\" media=\"(prefers-color-scheme: light)\">\n");
    out.push_str("<meta name=\"theme-color\" content=\"#181815\" media=\"(prefers-color-scheme: dark)\">\n");
    out.push_str("<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/workshop.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/plex-sans.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"preload\" href=\"/fonts/plex-mono.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>\n");
    out.push_str("<link rel=\"stylesheet\" href=\"/transcripts/style.css\">\n");
    let _ = writeln!(
        out,
        "<script type=\"application/ld+json\">{}</script>",
        json_ld_safe(&json_ld)
    );
    out.push_str("</head>\n<body id=\"top\" class=\"doc-page\">\n");

    render_top_header(&mut out);

    out.push_str("<main id=\"content\" class=\"wrap\">\n");
    out.push_str("  <nav class=\"crumbs\" aria-label=\"Breadcrumb\"><a href=\"/\">derekbreden.com</a> <span aria-hidden=\"true\">/</span> <a href=\"/transcripts/\">Transcripts</a>");
    if let Some(repo) = &archive.repo {
        let _ = write!(
            out,
            " <span aria-hidden=\"true\">/</span> <a href=\"/transcripts/archive/\">Archive</a> <span aria-hidden=\"true\">/</span> <span>{}</span>",
            html_escape(repo)
        );
    } else {
        out.push_str(" <span aria-hidden=\"true\">/</span> <span>Archive</span>");
    }
    out.push_str("</nav>\n");

    let _ = writeln!(
        out,
        "  <div class=\"archive-head\"><h1>{}</h1><span class=\"result-count\">{} sessions · page {} of {}</span></div>",
        html_escape(&heading),
        fmt_num(archive.total_sessions as i64),
        archive.page,
        archive.total_pages
    );

    let all_total: i64 = archive.repos.iter().map(|r| r.sessions).sum();
    out.push_str("  <nav class=\"repo-strip\" aria-label=\"Collections\">\n");
    let all_current = if archive.repo.is_none() {
        " aria-current=\"page\""
    } else {
        ""
    };
    let _ = writeln!(
        out,
        "    <a class=\"rel-link\" href=\"/transcripts/archive/\"{all_current}>All ({})</a>",
        fmt_num(all_total)
    );
    for r in &archive.repos {
        let current = if archive.repo.as_deref() == Some(r.repo.as_str()) {
            " aria-current=\"page\""
        } else {
            ""
        };
        let _ = writeln!(
            out,
            "    <a class=\"rel-link\" href=\"{}\"{current}>{} ({})</a>",
            html_escape(&repo_url_path(&r.repo)),
            html_escape(&r.repo),
            fmt_num(r.sessions)
        );
    }
    out.push_str("  </nav>\n");

    out.push_str("  <div class=\"results\">\n");
    for item in &archive.items {
        let href = session_url_path(&item.id);
        let _ = write!(
            out,
            "    <a class=\"session-row\" href=\"{}\">",
            html_escape(&href)
        );
        let _ = write!(
            out,
            "<span class=\"r-date\">{}</span>",
            html_escape(&central_date(&item.started_at))
        );
        let _ = write!(
            out,
            "<span class=\"r-repo\">{}</span>",
            html_escape(&item.repo)
        );
        let _ = write!(
            out,
            "<span class=\"r-rt\">{}</span>",
            html_escape(&item.runtime)
        );
        let _ = write!(
            out,
            "<span class=\"r-title\">{}</span>",
            html_escape(&item.title)
        );
        out.push_str("<span class=\"r-meta\">");
        if item.is_subagent {
            out.push_str("<span class=\"pill-sub\">sub</span>");
        }
        if item.expletive_count > 0 {
            let _ = write!(
                out,
                "<span class=\"pill-swear\">#! {}</span>",
                item.expletive_count
            );
        }
        let _ = write!(out, "<span>{}t</span>", fmt_num(item.turn_count));
        out.push_str("</span></a>\n");
    }
    out.push_str("  </div>\n");

    render_pager(&mut out, &base_path, archive.page, archive.total_pages);
    out.push_str("</main>\n");
    render_footer(&mut out, &archive.built_at);
    if let Some(insert) = html_insert {
        out.push_str(insert);
        out.push('\n');
    }
    out.push_str("</body>\n</html>\n");
    out
}

fn render_sitemap_xml(base_url: &str, data: &SitemapData) -> String {
    let mut out = String::with_capacity(1024 + data.sessions.len() * 145);
    out.push_str("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n");
    out.push_str("<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n");

    let built_day = iso_date(&data.built_at);
    let mut write_url = |path: &str, lastmod: &str| {
        out.push_str("  <url><loc>");
        out.push_str(&xml_escape(base_url));
        out.push_str(&xml_escape(path));
        out.push_str("</loc>");
        let day = iso_date(lastmod);
        if !day.is_empty() {
            out.push_str("<lastmod>");
            out.push_str(day);
            out.push_str("</lastmod>");
        }
        out.push_str("</url>\n");
    };

    write_url("/transcripts/", built_day);
    write_url("/transcripts/archive/", built_day);
    for repo in &data.repos {
        write_url(&repo_url_path(&repo.repo), &repo.latest_at);
    }
    for sess in &data.sessions {
        write_url(&session_url_path(&sess.id), &sess.lastmod);
    }
    out.push_str("</urlset>\n");
    out
}

#[derive(Debug, Deserialize)]
pub(crate) struct PageQuery {
    page: Option<String>,
}

enum ParsedPage {
    First,
    /// Client explicitly passed `?page=1`; redirect to canonical bare URL.
    RedirectFirst,
    Number(usize),
    Invalid,
}

fn parse_page(raw: &Option<String>) -> ParsedPage {
    let Some(val) = raw.as_deref() else {
        return ParsedPage::First;
    };
    match val.trim().parse::<usize>() {
        Ok(1) => ParsedPage::RedirectFirst,
        Ok(n) if n > 1 => ParsedPage::Number(n),
        _ => ParsedPage::Invalid,
    }
}

pub(crate) async fn handle_session_page(
    State(state): State<Arc<Transcripts>>,
    Path((runtime, rest)): Path<(String, String)>,
    Query(query): Query<PageQuery>,
    headers: HeaderMap,
) -> Response {
    let Some(db) = state.current() else {
        return unavailable_html();
    };

    if let Some(trimmed) = rest.strip_suffix('/') {
        if let Some(id) = decode_session_id(&runtime, trimmed) {
            let mut loc = session_url_path(&id);
            if let ParsedPage::Number(n) = parse_page(&query.page) {
                let _ = write!(loc, "?page={n}");
            }
            return permanent_redirect(&loc);
        }
        return not_found_html(&state.base_url, state.html_insert.as_deref());
    }

    let Some(id) = decode_session_id(&runtime, &rest) else {
        return not_found_html(&state.base_url, state.html_insert.as_deref());
    };

    let page = match parse_page(&query.page) {
        ParsedPage::First => 1,
        ParsedPage::RedirectFirst => return permanent_redirect(&session_url_path(&id)),
        ParsedPage::Number(n) => n,
        ParsedPage::Invalid => {
            return not_found_html(&state.base_url, state.html_insert.as_deref());
        }
    };

    let sha_tag = db.sha256.get(..16).unwrap_or(&db.sha256);
    let etag = make_etag(&format!("s3-{sha_tag}-{page}"));

    let offset = (page - 1).saturating_mul(SESSION_PAGE_TURNS);
    let path = db.path.clone();
    let id_owned = id.clone();
    let result = tokio::task::spawn_blocking(move || {
        fetch_session(&path, &id_owned, offset, SESSION_PAGE_TURNS)
    })
    .await;

    let data = match result {
        Ok(Ok(Some(data))) => data,
        Ok(Ok(None)) => return not_found_html(&state.base_url, state.html_insert.as_deref()),
        Ok(Err(error)) => {
            tracing::warn!(%error, "transcript session page query failed");
            return unavailable_html();
        }
        Err(error) => {
            tracing::warn!(%error, "transcript session page task failed");
            return unavailable_html();
        }
    };

    let total_turns = data.total_turns.max(0) as usize;
    let total_pages = total_turns.div_ceil(SESSION_PAGE_TURNS).max(1);
    if page > total_pages {
        return not_found_html(&state.base_url, state.html_insert.as_deref());
    }

    let html = render_session_html(
        &state.base_url,
        state.html_insert.as_deref(),
        &db,
        &data,
        page,
        total_pages,
    );
    cached_response(
        &headers,
        "text/html; charset=utf-8",
        "public, max-age=300",
        etag,
        Bytes::from(html),
        None,
    )
}

pub(crate) async fn handle_archive_redirect(Query(query): Query<PageQuery>) -> Response {
    match parse_page(&query.page) {
        ParsedPage::Number(n) => permanent_redirect(&format!("/transcripts/archive/?page={n}")),
        _ => permanent_redirect("/transcripts/archive/"),
    }
}

pub(crate) async fn handle_archive_page(
    State(state): State<Arc<Transcripts>>,
    Query(query): Query<PageQuery>,
    headers: HeaderMap,
) -> Response {
    serve_archive(state, None, query, headers).await
}

pub(crate) async fn handle_repo_redirect(
    Path(repo): Path<String>,
    Query(query): Query<PageQuery>,
) -> Response {
    let mut loc = repo_url_path(&repo);
    if let ParsedPage::Number(n) = parse_page(&query.page) {
        let _ = write!(loc, "?page={n}");
    }
    permanent_redirect(&loc)
}

pub(crate) async fn handle_repo_page(
    State(state): State<Arc<Transcripts>>,
    Path(repo): Path<String>,
    Query(query): Query<PageQuery>,
    headers: HeaderMap,
) -> Response {
    serve_archive(state, Some(repo), query, headers).await
}

async fn serve_archive(
    state: Arc<Transcripts>,
    repo: Option<String>,
    query: PageQuery,
    headers: HeaderMap,
) -> Response {
    let Some(db) = state.current() else {
        return unavailable_html();
    };

    let base_path = match &repo {
        Some(r) => repo_url_path(r),
        None => "/transcripts/archive/".to_string(),
    };

    let page = match parse_page(&query.page) {
        ParsedPage::First => 1,
        ParsedPage::RedirectFirst => return permanent_redirect(&base_path),
        ParsedPage::Number(n) => n,
        ParsedPage::Invalid => {
            return not_found_html(&state.base_url, state.html_insert.as_deref());
        }
    };

    let path = db.path.clone();
    let built_at = db.built_at.clone();
    let repo_owned = repo.clone();
    let result = tokio::task::spawn_blocking(move || {
        fetch_archive_page(
            &path,
            &built_at,
            repo_owned.as_deref(),
            page,
            ARCHIVE_PAGE_SIZE,
        )
    })
    .await;

    let archive = match result {
        Ok(Ok(Some(archive))) => archive,
        Ok(Ok(None)) => return not_found_html(&state.base_url, state.html_insert.as_deref()),
        Ok(Err(error)) => {
            tracing::warn!(%error, "transcript archive page query failed");
            return unavailable_html();
        }
        Err(error) => {
            tracing::warn!(%error, "transcript archive page task failed");
            return unavailable_html();
        }
    };

    let tag_scope = repo.as_deref().unwrap_or("all");
    let sha_tag = db.sha256.get(..16).unwrap_or(&db.sha256);
    let etag = make_etag(&format!("a2-{sha_tag}-{tag_scope}-{page}"));
    let html = render_archive_html(&state.base_url, state.html_insert.as_deref(), &archive);
    cached_response(
        &headers,
        "text/html; charset=utf-8",
        "public, max-age=300",
        etag,
        Bytes::from(html),
        None,
    )
}

pub(crate) async fn handle_sitemap(
    State(state): State<Arc<Transcripts>>,
    headers: HeaderMap,
) -> Response {
    let Some(db) = state.current() else {
        return unavailable_html();
    };

    let cached = if let Some(existing) = db.sitemap.get() {
        existing.clone()
    } else {
        let path = db.path.clone();
        let built_at = db.built_at.clone();
        let sha = db.sha256.clone();
        let base_url = state.base_url.clone();
        let built = tokio::task::spawn_blocking(move || {
            // Reserve headroom for `/transcripts/`, `/transcripts/archive/`, and per-repo pages.
            let data = fetch_sitemap_data(&path, &built_at, MAX_SITEMAP_URLS.saturating_sub(200))?;
            let xml = render_sitemap_xml(&base_url, &data);
            let plain = Bytes::from(xml);
            let gzip = gzip_bytes(&plain);
            let sha_tag = sha.get(..16).unwrap_or(&sha);
            let etag = make_etag(&format!("sm-{sha_tag}"));
            Ok::<_, crate::TranscriptsError>(CachedXml { etag, plain, gzip })
        })
        .await;

        match built {
            Ok(Ok(xml)) => db.sitemap.get_or_init(|| xml).clone(),
            Ok(Err(error)) => {
                tracing::warn!(%error, "transcript sitemap build failed");
                return unavailable_html();
            }
            Err(error) => {
                tracing::warn!(%error, "transcript sitemap task failed");
                return unavailable_html();
            }
        }
    };

    cached_response(
        &headers,
        "application/xml; charset=utf-8",
        "public, max-age=300",
        cached.etag,
        cached.plain,
        cached.gzip,
    )
}

pub(crate) async fn handle_not_found(State(state): State<Arc<Transcripts>>) -> Response {
    not_found_html(&state.base_url, state.html_insert.as_deref())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn encodes_and_decodes_all_session_id_shapes() {
        for (id, expected_path) in [
            (
                "claude:fe256419-2d79-43d6-9714-aa51eb1ddac9",
                "/transcripts/s/claude/fe256419-2d79-43d6-9714-aa51eb1ddac9",
            ),
            (
                "claude:00357680-778d-4471-acff-02e74d361763/agent-a0d5dd1b0021fcce1",
                "/transcripts/s/claude/00357680-778d-4471-acff-02e74d361763/agent-a0d5dd1b0021fcce1",
            ),
            (
                "markdown:may24chats/What is a bluff?",
                "/transcripts/s/markdown/may24chats/What%20is%20a%20bluff%3F",
            ),
            (
                "markdown:may24chats/Ambiguity of \"two thoughts\" reference",
                "/transcripts/s/markdown/may24chats/Ambiguity%20of%20%22two%20thoughts%22%20reference",
            ),
            (
                "markdown:may24chats/Dog's unusual sitting posture analysis",
                "/transcripts/s/markdown/may24chats/Dog%27s%20unusual%20sitting%20posture%20analysis",
            ),
        ] {
            assert_eq!(session_url_path(id), expected_path);
            let (rt, rest) = id.split_once(':').unwrap();
            assert_eq!(decode_session_id(rt, rest).as_deref(), Some(id));
        }
    }

    #[test]
    fn rejects_hostile_session_ids() {
        assert_eq!(decode_session_id("../etc", "passwd"), None);
        assert_eq!(decode_session_id("claude", "../secret"), None);
        assert_eq!(decode_session_id("claude", "a//b"), None);
        assert_eq!(decode_session_id("claude", "a\0b"), None);
        assert_eq!(decode_session_id("", "abc"), None);
    }

    #[test]
    fn renders_code_fences_and_escapes_html() {
        let mut out = String::new();
        render_message_body(
            &mut out,
            "Before <script>x</script>\n```rust\nfn main() { println!(\"<a>\"); }\n```\nAfter & done",
        );
        assert!(!out.contains("<script>"));
        assert!(out.contains("&lt;script&gt;x&lt;/script&gt;"));
        assert!(out.contains("<pre><code>fn main() { println!(&quot;&lt;a&gt;&quot;); }</code></pre>"));
        assert!(out.contains("After &amp; done"));
    }

    #[test]
    fn displays_the_date_of_the_central_hour() {
        assert_eq!(central_date("2026-12-27T00:13:54Z"), "2026-12-26");
        assert_eq!(central_date("2026-01-01T05:59:59.999999Z"), "2025-12-31");
        assert_eq!(central_date("2026-07-01T05:00:00.000Z"), "2026-07-01");
        assert_eq!(central_date("2026-07-01"), "2026-07-01");
        assert_eq!(central_date(""), "");
    }

    #[test]
    fn citations_keep_the_destination_visible_and_code_inert() {
        let mut out = String::new();
        render_message_body(
            &mut out,
            "[book](https://example.org/a%20b?q=1&b=2#L8) [bad](javascript:x) [bad](https://x.org/\"onclick=x) [lost](https://x.org/[private])\n```\n[code](https://example.org/)\n```",
        );
        assert_eq!(out.matches("<a ").count(), 1);
        assert!(out.contains(r#"[book](<a href="https://example.org/a%20b?q=1&amp;b=2#L8" rel="nofollow noreferrer">https://example.org/a%20b?q=1&amp;b=2#L8</a>)"#));
        assert!(out.contains("<pre><code>[code](https://example.org/)</code></pre>"));
    }

    #[test]
    fn json_ld_escapes_script_breakouts() {
        let v = serde_json::json!({"headline": "</script><img src=x>"});
        let s = json_ld_safe(&v);
        assert!(!s.contains("</script>"));
        assert!(s.contains("\\u003c/script\\u003e"));
    }
}
