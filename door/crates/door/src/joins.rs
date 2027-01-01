//! Same-origin relay and edge fan-out for truce.net's public Join broadcast.
//!
//! Each `door` machine opens one Server-Sent Events stream to the configured origin
//! (`{origin}/joins/stream`) and fans incoming public Join events out in memory to every open
//! visitor tab on every hosted site (`/-/joins/stream`), while proxying paged history at
//! `/-/joins` and serving the optional bottom-of-page script at `/-/joins.js`. Because every
//! request lands on the visitor's own host, hosted sites never connect to another origin.

use std::collections::HashMap;
use std::io::Write;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, OnceLock, RwLock};
use std::time::{Duration, Instant};

use bytes::Bytes;
use futures_util::StreamExt;
use http::header::{
    ACCEPT_ENCODING, ALLOW, CACHE_CONTROL, CONTENT_ENCODING, CONTENT_LENGTH, CONTENT_TYPE, ETAG,
    HeaderValue, IF_NONE_MATCH, VARY, X_CONTENT_TYPE_OPTIONS,
};
use http::{Method, Request, Response, StatusCode};
use http_body::Frame;
use http_body_util::{BodyExt, StreamBody};
use tokio::sync::{broadcast, watch};

use crate::record::{Body, full};

pub const SCRIPT_PATH: &str = "/-/joins.js";
pub const DATA_PATH: &str = "/-/joins";
pub const STREAM_PATH: &str = "/-/joins/stream";
/// Markup written into HTML pages on sites that enable the bottom Join trail.
pub const TAG: &str = r#"<script src="/-/joins.js" defer></script>"#;

const DEFAULT_LIMIT: u64 = 30;
const MAX_LIMIT: u64 = 100;
const MAX_CURSOR_LEN: usize = 128;
const MAX_CACHED_LIMITS: usize = 8;
const FIRST_PAGE_TTL: Duration = Duration::from_secs(5);
const UPSTREAM_TIMEOUT: Duration = Duration::from_secs(5);
const MAX_JSON_BYTES: usize = 256 * 1024;
const MAX_LINE_BYTES: usize = 32 * 1024;
const MAX_STREAM_CLIENTS: usize = 1000;
const PING_EVERY: Duration = Duration::from_secs(25);

const SCRIPT: &str = include_str!("joins.js");

struct PreparedScript {
    etag: HeaderValue,
    gzip: Bytes,
}

fn prepared() -> &'static PreparedScript {
    static PREPARED: OnceLock<PreparedScript> = OnceLock::new();
    PREPARED.get_or_init(|| {
        let digest = ring::digest::digest(&ring::digest::SHA256, SCRIPT.as_bytes());
        let tag = hex::encode(digest.as_ref().get(..12).unwrap_or_default());
        let mut encoder = flate2::write::GzEncoder::new(Vec::new(), flate2::Compression::best());
        let gzip = encoder
            .write_all(SCRIPT.as_bytes())
            .and_then(|()| encoder.finish())
            .unwrap_or_default();
        PreparedScript {
            etag: HeaderValue::from_str(&format!("\"{tag}\""))
                .unwrap_or_else(|_| HeaderValue::from_static("\"joins\"")),
            gzip: Bytes::from(gzip),
        }
    })
}

fn accepts_gzip<B>(req: &Request<B>) -> bool {
    req.headers()
        .get_all(ACCEPT_ENCODING)
        .iter()
        .filter_map(|value| value.to_str().ok())
        .flat_map(|value| value.split(','))
        .any(|coding| {
            let mut parts = coding.split(';');
            let name = parts.next().unwrap_or("").trim();
            let refused = parts.any(|p| matches!(p.trim(), "q=0" | "q=0.0" | "q=0.00" | "q=0.000"));
            name.eq_ignore_ascii_case("gzip") && !refused
        })
}

fn plain(status: StatusCode, content_type: &'static str, body: Bytes) -> Response<Body> {
    let mut response = Response::new(full(body));
    *response.status_mut() = status;
    let headers = response.headers_mut();
    headers.insert(CONTENT_TYPE, HeaderValue::from_static(content_type));
    headers.insert(CACHE_CONTROL, HeaderValue::from_static("no-cache"));
    response
}

/// Answers a request for `/-/joins.js`.
pub fn script<B>(req: &Request<B>) -> Response<Body> {
    let head = match *req.method() {
        Method::GET => false,
        Method::HEAD => true,
        _ => {
            let mut response = plain(StatusCode::METHOD_NOT_ALLOWED, "text/plain; charset=utf-8", Bytes::new());
            response
                .headers_mut()
                .insert(ALLOW, HeaderValue::from_static("GET, HEAD"));
            return response;
        }
    };
    let prepared = prepared();
    let unchanged = req
        .headers()
        .get(IF_NONE_MATCH)
        .and_then(|value| value.to_str().ok())
        .is_some_and(|value| {
            let own = prepared.etag.to_str().unwrap_or("");
            value
                .split(',')
                .map(|tag| tag.trim().trim_start_matches("W/"))
                .any(|tag| tag == own || tag == "*")
        });
    let gzip = !prepared.gzip.is_empty() && accepts_gzip(req);
    let body: Bytes = if gzip {
        prepared.gzip.clone()
    } else {
        Bytes::from_static(SCRIPT.as_bytes())
    };
    let mut response = Response::new(full(if head || unchanged {
        Bytes::new()
    } else {
        body.clone()
    }));
    let headers = response.headers_mut();
    headers.insert(
        CACHE_CONTROL,
        HeaderValue::from_static("public, max-age=3600"),
    );
    headers.insert(ETAG, prepared.etag.clone());
    headers.insert(VARY, HeaderValue::from_static("Accept-Encoding"));
    if unchanged {
        *response.status_mut() = StatusCode::NOT_MODIFIED;
        return response;
    }
    headers.insert(
        CONTENT_TYPE,
        HeaderValue::from_static("text/javascript; charset=utf-8"),
    );
    headers.insert(X_CONTENT_TYPE_OPTIONS, HeaderValue::from_static("nosniff"));
    headers.insert(CONTENT_LENGTH, HeaderValue::from(body.len()));
    if gzip {
        headers.insert(CONTENT_ENCODING, HeaderValue::from_static("gzip"));
    }
    response
}

/// Strict query parameters accepted by `/-/joins`.
#[derive(Debug, Clone, PartialEq, Eq)]
struct PageParams {
    before: Option<String>,
    limit: u64,
}

fn is_valid_cursor(raw: &str) -> bool {
    !raw.is_empty()
        && raw.len() <= MAX_CURSOR_LEN
        && raw
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || b == b'-' || b == b'_')
}

fn parse_query(query: Option<&str>) -> PageParams {
    let mut before = None;
    let mut limit = DEFAULT_LIMIT;
    if let Some(q) = query {
        for pair in q.split('&') {
            if let Some((key, raw)) = pair.split_once('=') {
                if key == "before" && is_valid_cursor(raw) {
                    before = Some(raw.to_string());
                } else if key == "limit"
                    && let Ok(val) = raw.parse::<u64>()
                    && val > 0
                {
                    limit = val.min(MAX_LIMIT);
                }
            }
        }
    }
    PageParams { before, limit }
}

/// Pulls JSON event payloads out of an incoming Server-Sent Events byte stream.
struct SseParser {
    buf: Vec<u8>,
    event: String,
    data: Vec<String>,
}

impl SseParser {
    fn new() -> Self {
        Self {
            buf: Vec::new(),
            event: String::new(),
            data: Vec::new(),
        }
    }

    fn push(&mut self, chunk: &[u8]) -> Vec<String> {
        let mut out = Vec::new();
        for &byte in chunk {
            if byte == b'\n' {
                if self.buf.last() == Some(&b'\r') {
                    self.buf.pop();
                }
                if self.buf.is_empty() {
                    if !self.data.is_empty() && (self.event.is_empty() || self.event == "join") {
                        out.push(self.data.join("\n"));
                    }
                    self.event.clear();
                    self.data.clear();
                } else if let Ok(line) = std::str::from_utf8(&self.buf) {
                    if let Some(rest) = line.strip_prefix("event:") {
                        self.event = rest.trim().to_string();
                    } else if let Some(rest) = line.strip_prefix("data:") {
                        self.data.push(rest.trim_start().to_string());
                    }
                }
                self.buf.clear();
            } else if self.buf.len() < MAX_LINE_BYTES {
                self.buf.push(byte);
            }
        }
        out
    }
}

struct StreamGuard(Arc<AtomicUsize>);

impl Drop for StreamGuard {
    fn drop(&mut self) {
        self.0.fetch_sub(1, Ordering::Relaxed);
    }
}

/// Holds one shared upstream SSE connection and short-lived first-page cache for every site
/// on this `door` machine.
pub struct JoinsRelay {
    origin: String,
    client: reqwest::Client,
    stream_client: reqwest::Client,
    tx: broadcast::Sender<String>,
    first_pages: RwLock<HashMap<u64, (Instant, Bytes)>>,
    active_streams: Arc<AtomicUsize>,
    shutdown: watch::Receiver<bool>,
}

impl JoinsRelay {
    /// Starts the relay and its single upstream SSE listener.
    pub fn start(origin: String, shutdown: watch::Receiver<bool>) -> anyhow::Result<Arc<Self>> {
        let origin = origin.trim_end_matches('/').to_string();
        let client = reqwest::Client::builder()
            .user_agent("door-joins/1")
            .timeout(UPSTREAM_TIMEOUT)
            .build()?;
        let stream_client = reqwest::Client::builder()
            .user_agent("door-joins/1")
            .connect_timeout(Duration::from_secs(10))
            .build()?;
        let (tx, _) = broadcast::channel(128);
        let relay = Arc::new(Self {
            origin,
            client,
            stream_client,
            tx,
            first_pages: RwLock::new(HashMap::new()),
            active_streams: Arc::new(AtomicUsize::new(0)),
            shutdown: shutdown.clone(),
        });
        tokio::spawn(relay.clone().upstream_loop(shutdown));
        Ok(relay)
    }

    fn invalidate_cache(&self) {
        if let Ok(mut guard) = self.first_pages.write() {
            guard.clear();
        }
    }

    fn cached_first_page(&self, limit: u64) -> Option<Bytes> {
        let guard = self.first_pages.read().ok()?;
        let (at, bytes) = guard.get(&limit)?;
        (at.elapsed() < FIRST_PAGE_TTL).then(|| bytes.clone())
    }

    fn store_first_page(&self, limit: u64, bytes: Bytes) {
        if let Ok(mut guard) = self.first_pages.write() {
            guard.retain(|_, (at, _)| at.elapsed() < FIRST_PAGE_TTL);
            if guard.len() >= MAX_CACHED_LIMITS && !guard.contains_key(&limit) {
                guard.clear();
            }
            guard.insert(limit, (Instant::now(), bytes));
        }
    }

    fn publish_event(&self, payload: String) {
        self.invalidate_cache();
        let _ = self.tx.send(payload);
    }

    async fn upstream_loop(self: Arc<Self>, mut shutdown: watch::Receiver<bool>) {
        let url = format!("{}/joins/stream", self.origin);
        let mut backoff = Duration::from_secs(2);
        loop {
            if *shutdown.borrow() {
                break;
            }
            let connected = tokio::select! {
                _ = shutdown.changed() => break,
                res = self.stream_client.get(&url).header("Accept", "text/event-stream").send() => res,
            };
            match connected {
                Ok(resp) if resp.status().is_success() => {
                    backoff = Duration::from_secs(2);
                    let mut parser = SseParser::new();
                    let mut body = resp.bytes_stream();
                    loop {
                        let next = tokio::select! {
                            _ = shutdown.changed() => return,
                            item = body.next() => item,
                        };
                        match next {
                            Some(Ok(chunk)) => {
                                for payload in parser.push(&chunk) {
                                    self.publish_event(payload);
                                }
                            }
                            Some(Err(error)) => {
                                tracing::debug!(%error, "joins upstream stream interrupted");
                                break;
                            }
                            None => break,
                        }
                    }
                }
                Ok(resp) => {
                    tracing::debug!(status = %resp.status(), "joins upstream stream unavailable");
                }
                Err(error) => {
                    tracing::debug!(%error, "joins upstream stream connect error");
                }
            }
            tokio::select! {
                _ = shutdown.changed() => break,
                _ = tokio::time::sleep(backoff) => {}
            }
            backoff = (backoff * 2).min(Duration::from_secs(30));
        }
    }

    /// Proxies `GET /-/joins` same-origin from `{origin}/joins.json`.
    pub async fn data<B>(&self, req: &Request<B>) -> Response<Body> {
        let head = match *req.method() {
            Method::GET => false,
            Method::HEAD => true,
            _ => {
                let mut response = plain(StatusCode::METHOD_NOT_ALLOWED, "text/plain; charset=utf-8", Bytes::new());
                response
                    .headers_mut()
                    .insert(ALLOW, HeaderValue::from_static("GET, HEAD"));
                return response;
            }
        };
        let params = parse_query(req.uri().query());
        let cacheable = params.before.is_none();
        if cacheable && let Some(cached) = self.cached_first_page(params.limit) {
            return plain(
                StatusCode::OK,
                "application/json; charset=utf-8",
                if head { Bytes::new() } else { cached },
            );
        }

        let mut url = format!("{}/joins.json?limit={}", self.origin, params.limit);
        if let Some(before) = &params.before {
            url.push_str(&format!("&before={before}"));
        }
        let response = match self.client.get(&url).send().await {
            Ok(resp) if resp.status().is_success() => resp,
            Ok(resp) => {
                tracing::debug!(status = %resp.status(), "joins upstream returned error");
                return plain(
                    StatusCode::BAD_GATEWAY,
                    "application/json; charset=utf-8",
                    Bytes::from_static(br#"{"joins":[],"has_more":false}"#),
                );
            }
            Err(error) => {
                tracing::debug!(%error, "joins upstream fetch failed");
                return plain(
                    StatusCode::BAD_GATEWAY,
                    "application/json; charset=utf-8",
                    Bytes::from_static(br#"{"joins":[],"has_more":false}"#),
                );
            }
        };

        let mut collected = Vec::new();
        let mut stream = response.bytes_stream();
        while let Some(item) = stream.next().await {
            match item {
                Ok(chunk) if collected.len().saturating_add(chunk.len()) <= MAX_JSON_BYTES => {
                    collected.extend_from_slice(&chunk);
                }
                _ => {
                    return plain(
                        StatusCode::BAD_GATEWAY,
                        "application/json; charset=utf-8",
                        Bytes::from_static(br#"{"joins":[],"has_more":false}"#),
                    );
                }
            }
        }
        let bytes = Bytes::from(collected);
        if cacheable {
            self.store_first_page(params.limit, bytes.clone());
        }
        plain(
            StatusCode::OK,
            "application/json; charset=utf-8",
            if head { Bytes::new() } else { bytes },
        )
    }

    /// Fans out live Join events to a browser `EventSource` on `GET /-/joins/stream`.
    pub fn stream<B>(&self, req: &Request<B>) -> Response<Body> {
        if *req.method() != Method::GET {
            let mut response = plain(StatusCode::METHOD_NOT_ALLOWED, "text/plain; charset=utf-8", Bytes::new());
            response
                .headers_mut()
                .insert(ALLOW, HeaderValue::from_static("GET"));
            return response;
        }
        let prev = self.active_streams.fetch_add(1, Ordering::Relaxed);
        if prev >= MAX_STREAM_CLIENTS {
            self.active_streams.fetch_sub(1, Ordering::Relaxed);
            return plain(
                StatusCode::SERVICE_UNAVAILABLE,
                "text/plain; charset=utf-8",
                Bytes::from_static(b"Too many open streams\n"),
            );
        }
        let guard = StreamGuard(self.active_streams.clone());
        let rx = self.tx.subscribe();
        let shutdown = self.shutdown.clone();
        let mut ping = tokio::time::interval(PING_EVERY);
        ping.set_missed_tick_behavior(tokio::time::MissedTickBehavior::Delay);
        let initial = true;

        let body_stream = futures_util::stream::unfold(
            (guard, rx, shutdown, ping, initial),
            |(guard, mut rx, mut shutdown, mut ping, initial)| async move {
                if initial {
                    ping.tick().await;
                    let frame = Frame::data(Bytes::from_static(b"retry: 5000\n: connected\n\n"));
                    return Some((Ok::<_, std::io::Error>(frame), (guard, rx, shutdown, ping, false)));
                }
                loop {
                    tokio::select! {
                        _ = shutdown.changed() => return None,
                        _ = ping.tick() => {
                            let frame = Frame::data(Bytes::from_static(b": ping\n\n"));
                            return Some((Ok(frame), (guard, rx, shutdown, ping, false)));
                        }
                        recv = rx.recv() => match recv {
                            Ok(payload) => {
                                let msg = format!("event: join\ndata: {payload}\n\n");
                                let frame = Frame::data(Bytes::from(msg));
                                return Some((Ok(frame), (guard, rx, shutdown, ping, false)));
                            }
                            Err(broadcast::error::RecvError::Lagged(_)) => continue,
                            Err(broadcast::error::RecvError::Closed) => return None,
                        }
                    }
                }
            },
        );

        let mut response = Response::new(StreamBody::new(body_stream).boxed_unsync());
        *response.status_mut() = StatusCode::OK;
        let headers = response.headers_mut();
        headers.insert(
            CONTENT_TYPE,
            HeaderValue::from_static("text/event-stream; charset=utf-8"),
        );
        headers.insert(
            CACHE_CONTROL,
            HeaderValue::from_static("no-cache, no-transform"),
        );
        headers.insert(
            http::header::HeaderName::from_static("x-accel-buffering"),
            HeaderValue::from_static("no"),
        );
        response
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn query_parser_accepts_opaque_cursors_and_bounds_limit() {
        assert_eq!(
            parse_query(None),
            PageParams {
                before: None,
                limit: 30
            }
        );
        assert_eq!(
            parse_query(Some("before=aB3_-9xyzToken&limit=50")),
            PageParams {
                before: Some("aB3_-9xyzToken".into()),
                limit: 50
            }
        );
        assert_eq!(
            parse_query(Some("before=bad%20cursor&limit=9999&extra=1")),
            PageParams {
                before: None,
                limit: 100
            }
        );
        assert_eq!(
            parse_query(Some("before=&limit=0")),
            PageParams {
                before: None,
                limit: 30
            }
        );
    }

    #[test]
    fn first_page_cache_serves_each_caller_limit_and_invalidates_on_live_join() {
        let (_shutdown_tx, shutdown_rx) = watch::channel(false);
        let (tx, _) = broadcast::channel(16);
        let relay = JoinsRelay {
            origin: "https://example.invalid".into(),
            client: reqwest::Client::new(),
            stream_client: reqwest::Client::new(),
            tx,
            first_pages: RwLock::new(HashMap::new()),
            active_streams: Arc::new(AtomicUsize::new(0)),
            shutdown: shutdown_rx,
        };
        relay.store_first_page(20, Bytes::from_static(b"{\"joins\":[20]}"));
        relay.store_first_page(50, Bytes::from_static(b"{\"joins\":[50]}"));
        assert_eq!(
            relay.cached_first_page(20),
            Some(Bytes::from_static(b"{\"joins\":[20]}"))
        );
        assert_eq!(
            relay.cached_first_page(50),
            Some(Bytes::from_static(b"{\"joins\":[50]}"))
        );
        relay.publish_event(r#"{"id":"abcd1234","place":"Nebraska, United States"}"#.into());
        assert_eq!(relay.cached_first_page(20), None);
        assert_eq!(relay.cached_first_page(50), None);
    }

    #[test]
    fn sse_parser_extracts_join_events_across_chunks() {
        let mut parser = SseParser::new();
        assert!(parser.push(b": connected\n\n").is_empty());
        assert!(parser.push(b"id: 5\nevent: join\ndata: {\"id\":5").is_empty());
        let events = parser.push(b",\"place\":\"Lincoln, Nebraska\"}\r\n\r\n");
        assert_eq!(events, vec![r#"{"id":5,"place":"Lincoln, Nebraska"}"#]);
        // Non-join events are ignored
        assert!(
            parser
                .push(b"event: other\ndata: ignored\n\n")
                .is_empty()
        );
    }

    #[test]
    fn script_only_fetches_same_origin_and_never_touches_storage() {
        assert!(TAG.contains(SCRIPT_PATH));
        assert!(SCRIPT.contains("/-/joins"));
        assert!(SCRIPT.contains("/-/joins/stream"));
        for forbidden in ["cookie", "localStorage", "sessionStorage", "indexedDB"] {
            assert!(!SCRIPT.contains(forbidden), "joins.js uses {forbidden}");
        }
    }

    #[tokio::test]
    async fn script_serves_etag_and_gzip() {
        let req = Request::builder()
            .method("GET")
            .uri(SCRIPT_PATH)
            .header("accept-encoding", "gzip")
            .body(())
            .unwrap();
        let resp = script(&req);
        assert_eq!(resp.status(), StatusCode::OK);
        assert_eq!(resp.headers().get(CONTENT_ENCODING).unwrap(), "gzip");
        let etag = resp.headers().get(ETAG).unwrap().to_str().unwrap().to_string();

        let again = Request::builder()
            .method("GET")
            .uri(SCRIPT_PATH)
            .header("if-none-match", etag)
            .body(())
            .unwrap();
        assert_eq!(script(&again).status(), StatusCode::NOT_MODIFIED);
    }

    #[tokio::test]
    async fn broadcast_fans_out_live_events_to_sse_subscribers() {
        let (shutdown_tx, shutdown_rx) = watch::channel(false);
        let (tx, _) = broadcast::channel(16);
        let relay = JoinsRelay {
            origin: "https://example.invalid".into(),
            client: reqwest::Client::new(),
            stream_client: reqwest::Client::new(),
            tx,
            first_pages: RwLock::new(HashMap::new()),
            active_streams: Arc::new(AtomicUsize::new(0)),
            shutdown: shutdown_rx,
        };
        let req = Request::builder().method("GET").uri(STREAM_PATH).body(()).unwrap();
        let resp = relay.stream(&req);
        assert_eq!(resp.status(), StatusCode::OK);
        assert_eq!(
            resp.headers().get(CONTENT_TYPE).unwrap(),
            "text/event-stream; charset=utf-8"
        );
        let mut body = resp.into_body();
        let first = body.frame().await.unwrap().unwrap().into_data().unwrap();
        assert!(std::str::from_utf8(&first).unwrap().contains(": connected"));

        relay.publish_event(r#"{"id":7,"place":"Papillion, Nebraska"}"#.into());
        let next = body.frame().await.unwrap().unwrap().into_data().unwrap();
        let text = std::str::from_utf8(&next).unwrap();
        assert!(text.contains("event: join"));
        assert!(text.contains("Papillion, Nebraska"));

        let _ = shutdown_tx.send(true);
        assert!(body.frame().await.is_none());
    }
}
