//! Read-only SQLite + FTS5 queries over the scrubbed public transcripts database.

use std::path::Path;

use rusqlite::types::Value;
use rusqlite::{Connection, OpenFlags, OptionalExtension, params_from_iter};
use serde::Serialize;

use crate::TranscriptsError;

const MAX_LIMIT: usize = 50;
const DEFAULT_LIMIT: usize = 25;
const MAX_OFFSET: usize = 50_000;
const MAX_SESSION_TURNS: usize = 400;
const DEFAULT_SESSION_TURNS: usize = 200;
const MAX_QUERY_LEN: usize = 200;

/// Metadata loaded from a validated database file.
#[derive(Debug, Clone)]
pub(crate) struct DbMeta {
    pub built_at: String,
    pub stats_json: String,
    pub recordings: crate::audio::Recordings,
}

pub(crate) fn open_readonly(path: &Path) -> Result<Connection, TranscriptsError> {
    let conn = Connection::open_with_flags(
        path,
        OpenFlags::SQLITE_OPEN_READ_ONLY | OpenFlags::SQLITE_OPEN_NO_MUTEX,
    )?;
    conn.busy_timeout(std::time::Duration::from_secs(5))?;
    // Guard against pathological queries starving other requests.
    let _ = conn.pragma_update(None, "query_only", "ON");
    Ok(conn)
}

pub(crate) fn validate_and_read_meta(path: &Path) -> Result<DbMeta, TranscriptsError> {
    let conn = open_readonly(path)?;
    let version: Option<String> = conn
        .query_row("SELECT v FROM meta WHERE k = 'schema_version'", [], |r| r.get(0))
        .optional()?;
    if version.as_deref() != Some("1") {
        return Err(TranscriptsError::InvalidDb(format!(
            "unsupported schema_version {version:?}"
        )));
    }
    let built_at: String = conn
        .query_row("SELECT v FROM meta WHERE k = 'built_at'", [], |r| r.get(0))
        .optional()?
        .unwrap_or_default();
    let stats_json: String = conn
        .query_row("SELECT v FROM meta WHERE k = 'stats_json'", [], |r| r.get(0))
        .optional()?
        .ok_or_else(|| TranscriptsError::InvalidDb("missing meta.stats_json".into()))?;
    // Ensure stats_json is valid JSON before going live.
    serde_json::from_str::<serde_json::Value>(&stats_json)
        .map_err(|e| TranscriptsError::InvalidDb(format!("corrupt stats_json: {e}")))?;
    // Confirm the core tables and FTS index exist.
    let _: i64 = conn.query_row("SELECT COUNT(*) FROM sessions", [], |r| r.get(0))?;
    let _: i64 = conn.query_row("SELECT COUNT(*) FROM turns", [], |r| r.get(0))?;
    Ok(DbMeta {
        built_at,
        stats_json,
        recordings: crate::audio::Recordings::load(&conn),
    })
}

#[derive(Debug, Default, Clone)]
pub struct SearchParams {
    pub q: Option<String>,
    pub repo: Option<String>,
    pub runtime: Option<String>,
    pub month: Option<String>,
    pub hour: Option<u8>,
    pub expletive: Option<String>,
    pub scope: Option<String>,
    pub subagents: Option<bool>,
    pub sort: Option<String>,
    pub limit: Option<usize>,
    pub offset: Option<usize>,
}

#[derive(Debug, Serialize)]
pub struct SearchResponse {
    pub mode: &'static str,
    pub total: usize,
    pub limit: usize,
    pub offset: usize,
    pub built_at: String,
    pub items: Vec<SearchItem>,
}

#[derive(Debug, Serialize)]
#[serde(untagged)]
pub enum SearchItem {
    Session(SessionSummary),
    Turn(TurnHit),
}

#[derive(Debug, Serialize)]
pub struct SessionSummary {
    pub id: String,
    pub runtime: String,
    pub repo: String,
    pub is_subagent: bool,
    pub parent_id: Option<String>,
    pub title: String,
    pub model: String,
    pub started_at: String,
    pub ended_at: String,
    pub month: String,
    pub turn_count: i64,
    pub human_turns: i64,
    pub user_words: i64,
    pub assistant_words: i64,
    pub expletive_count: i64,
}

#[derive(Debug, Serialize)]
pub struct TurnHit {
    pub id: i64,
    pub session_id: String,
    pub permalink: String,
    pub seq: i64,
    pub role: String,
    pub origin: String,
    pub is_human: bool,
    pub timestamp: String,
    pub hour_ct: Option<i64>,
    pub repo: String,
    pub runtime: String,
    pub is_subagent: bool,
    pub session_title: String,
    pub expletives: Vec<String>,
    pub snippet: String,
}

#[derive(Debug, Serialize)]
pub struct SessionResponse {
    pub session: SessionSummary,
    pub parent: Option<SessionRef>,
    pub children: Vec<SessionRef>,
    pub total_turns: i64,
    pub offset: usize,
    pub limit: usize,
    pub turns: Vec<SessionTurn>,
}

#[derive(Debug, Serialize)]
pub struct SessionRef {
    pub id: String,
    pub title: String,
    pub runtime: String,
    pub turn_count: i64,
    pub started_at: String,
}

#[derive(Debug, Serialize)]
pub struct SessionTurn {
    pub id: i64,
    pub seq: i64,
    pub role: String,
    pub origin: String,
    pub is_human: bool,
    pub timestamp: String,
    pub hour_ct: Option<i64>,
    pub expletives: Vec<String>,
    pub text: String,
}

/// Converts arbitrary user text into a safe FTS5 MATCH expression.
/// Preserves quoted phrases and turns bare terms into quoted prefix matches so punctuation,
/// colons, booleans, or unbalanced quotes never cause an FTS5 syntax error.
pub(crate) fn sanitize_fts_query(raw: &str) -> Option<String> {
    let clipped: String = raw.chars().take(MAX_QUERY_LEN).collect();
    let mut parts: Vec<String> = Vec::new();
    let mut chars = clipped.chars().peekable();

    while let Some(&ch) = chars.peek() {
        if ch.is_whitespace() {
            chars.next();
            continue;
        }
        if ch == '"' {
            chars.next();
            let mut phrase = String::new();
            for c in chars.by_ref() {
                if c == '"' {
                    break;
                }
                if c.is_alphanumeric() || c == '\'' || c == '-' || c.is_whitespace() {
                    phrase.push(c);
                } else {
                    phrase.push(' ');
                }
            }
            let cleaned: Vec<&str> = phrase.split_whitespace().collect();
            if !cleaned.is_empty() {
                parts.push(format!("\"{}\"", cleaned.join(" ")));
            }
            continue;
        }
        let mut token = String::new();
        while let Some(&c) = chars.peek() {
            if c.is_whitespace() || c == '"' {
                break;
            }
            chars.next();
            if c.is_alphanumeric() || c == '\'' {
                token.push(c);
            } else if !token.is_empty() {
                break;
            }
        }
        if !token.is_empty() {
            // Quote each token so FTS5 reserved words (AND/OR/NOT/NEAR) are treated as literals.
            if token.chars().count() >= 3 {
                parts.push(format!("\"{token}\"*"));
            } else {
                parts.push(format!("\"{token}\""));
            }
        }
        if parts.len() >= 12 {
            break;
        }
    }

    if parts.is_empty() {
        None
    } else {
        Some(parts.join(" AND "))
    }
}

fn expletive_word_matches_family(word_lower: &str, family: &str) -> bool {
    let matches_any = word_lower.contains("fuck")
        || word_lower.contains("shit")
        || word_lower.contains("damn")
        || word_lower == "hell"
        || word_lower.starts_with("crap")
        || word_lower.starts_with("piss")
        || word_lower == "wtf"
        || word_lower.starts_with("bastard")
        || word_lower.starts_with("bitch")
        || word_lower.starts_with("asshole")
        || word_lower == "dumbass"
        || word_lower == "jackass"
        || word_lower == "smartass"
        || word_lower.starts_with("half-ass")
        || word_lower.starts_with("halfass");
    if !matches_any {
        return false;
    }
    let fam = if word_lower.contains("fuck") {
        "fuck"
    } else if word_lower.contains("shit") {
        "shit"
    } else if word_lower.contains("damn") {
        "damn"
    } else if word_lower == "hell" {
        "hell"
    } else if word_lower.starts_with("crap") {
        "crap"
    } else {
        "other"
    };
    family == "any" || fam == family
}

/// Centers a ~280-char snippet around the first expletive matching `family`, wrapping
/// matched words in `\u{001e}...\u{001f}` so long prompts or `[Attached: ...]` prefixes
/// never hide the expletive.
fn expletive_snippet(text: &str, family: &str) -> String {
    let mut match_spans: Vec<(usize, usize)> = Vec::new();
    let bytes = text.as_bytes();
    let mut i = 0;
    while i < bytes.len() {
        if bytes[i].is_ascii_alphabetic() {
            let start = i;
            while i < bytes.len() && (bytes[i].is_ascii_alphabetic() || bytes[i] == b'-') {
                i += 1;
            }
            let end = i;
            let raw_tok = &text[start..end];
            let lower = raw_tok.to_ascii_lowercase();
            let trimmed = lower.trim_matches('-');
            if expletive_word_matches_family(trimmed, family) {
                match_spans.push((start, end));
            }
        } else {
            i += 1;
        }
    }

    let Some(&(first_start, first_end)) = match_spans.first() else {
        return text.chars().take(300).collect();
    };

    // Snap slice boundaries to UTF-8 char boundaries ~120 bytes before and ~180 bytes after.
    let mut win_start = first_start.saturating_sub(120);
    while win_start > 0 && !text.is_char_boundary(win_start) {
        win_start -= 1;
    }
    if win_start > 0
        && let Some(sp) = text[win_start..first_start].find(char::is_whitespace)
    {
        win_start += sp + 1;
    }
    let mut win_end = (first_end + 180).min(text.len());
    while win_end < text.len() && !text.is_char_boundary(win_end) {
        win_end += 1;
    }
    if win_end < text.len()
        && let Some(sp) = text[first_end..win_end].rfind(char::is_whitespace)
    {
        win_end = first_end + sp;
    }

    let mut out = String::with_capacity((win_end - win_start) + 24);
    if win_start > 0 {
        out.push('…');
    }
    let mut cursor = win_start;
    for &(ms, me) in &match_spans {
        if me <= win_start || ms >= win_end {
            continue;
        }
        let s = ms.max(win_start);
        let e = me.min(win_end);
        if s > cursor {
            out.push_str(&text[cursor..s]);
        }
        out.push('\u{001e}');
        out.push_str(&text[s..e]);
        out.push('\u{001f}');
        cursor = e;
    }
    if cursor < win_end {
        out.push_str(&text[cursor..win_end]);
    }
    if win_end < text.len() {
        out.push('…');
    }
    out
}

fn parse_expletive_tags(raw: &str) -> Vec<String> {
    raw.split(',')
        .map(str::trim)
        .filter(|s| !s.is_empty())
        .map(str::to_string)
        .collect()
}

fn valid_expletive_family(raw: &str) -> Option<&'static str> {
    match raw {
        "any" => Some("any"),
        "damn" => Some("damn"),
        "hell" => Some("hell"),
        "shit" => Some("shit"),
        "fuck" => Some("fuck"),
        "crap" => Some("crap"),
        "other" => Some("other"),
        _ => None,
    }
}

fn clean_filter(raw: &Option<String>, max_len: usize) -> Option<String> {
    raw.as_deref()
        .map(str::trim)
        .filter(|s| !s.is_empty() && s.len() <= max_len)
        .map(str::to_string)
}

pub(crate) fn run_search(
    path: &Path,
    built_at: &str,
    params: &SearchParams,
) -> Result<SearchResponse, TranscriptsError> {
    let conn = open_readonly(path)?;
    let limit = params.limit.unwrap_or(DEFAULT_LIMIT).clamp(1, MAX_LIMIT);
    let offset = params.offset.unwrap_or(0).min(MAX_OFFSET);
    let fts_query = params
        .q
        .as_deref()
        .and_then(sanitize_fts_query);
    let repo = clean_filter(&params.repo, 80);
    let runtime = clean_filter(&params.runtime, 32);
    let month = clean_filter(&params.month, 7).filter(|m| {
        m.len() == 7
            && m.as_bytes().get(4) == Some(&b'-')
            && m.bytes().enumerate().all(|(i, b)| i == 4 || b.is_ascii_digit())
    });
    let hour = params.hour.filter(|h| *h < 24);
    let expletive = params
        .expletive
        .as_deref()
        .map(str::trim)
        .and_then(valid_expletive_family);
    let human_only = params.scope.as_deref() == Some("human");
    let include_subagents = params.subagents.unwrap_or(true);
    let sort = params.sort.as_deref().unwrap_or("newest");

    // Turn-level search whenever there's a text query, expletive filter, hour filter, or human-only scope.
    let turn_mode = fts_query.is_some() || expletive.is_some() || hour.is_some() || human_only;

    if turn_mode {
        search_turns(
            &conn,
            built_at,
            fts_query.as_deref(),
            repo.as_deref(),
            runtime.as_deref(),
            month.as_deref(),
            hour,
            expletive,
            human_only,
            include_subagents,
            sort,
            limit,
            offset,
        )
    } else {
        browse_sessions(
            &conn,
            built_at,
            repo.as_deref(),
            runtime.as_deref(),
            month.as_deref(),
            include_subagents,
            sort,
            limit,
            offset,
        )
    }
}

#[allow(clippy::too_many_arguments)]
fn browse_sessions(
    conn: &Connection,
    built_at: &str,
    repo: Option<&str>,
    runtime: Option<&str>,
    month: Option<&str>,
    include_subagents: bool,
    sort: &str,
    limit: usize,
    offset: usize,
) -> Result<SearchResponse, TranscriptsError> {
    let mut clauses: Vec<&'static str> = Vec::new();
    let mut vals: Vec<Value> = Vec::new();

    if let Some(r) = repo {
        clauses.push("repo = ?");
        vals.push(Value::Text(r.to_string()));
    }
    if let Some(rt) = runtime {
        if rt == "other" {
            clauses.push("runtime NOT IN ('claude', 'codex', 'antigravity')");
        } else {
            clauses.push("runtime = ?");
            vals.push(Value::Text(rt.to_string()));
        }
    }
    if let Some(m) = month {
        clauses.push("month = ?");
        vals.push(Value::Text(m.to_string()));
    }
    if !include_subagents {
        clauses.push("is_subagent = 0");
    }

    let where_sql = if clauses.is_empty() {
        String::new()
    } else {
        format!("WHERE {}", clauses.join(" AND "))
    };

    let count_sql = format!("SELECT COUNT(*) FROM sessions {where_sql}");
    let total: i64 = conn.query_row(&count_sql, params_from_iter(vals.iter()), |r| r.get(0))?;

    let order_sql = match sort {
        "oldest" => "ORDER BY started_at ASC",
        "turns" => "ORDER BY turn_count DESC, started_at DESC",
        "colorful" => "ORDER BY expletive_count DESC, started_at DESC",
        _ => "ORDER BY started_at DESC",
    };

    let list_sql = format!(
        "SELECT id, runtime, repo, is_subagent, parent_id, title, COALESCE(model, ''), \
         COALESCE(started_at, ''), COALESCE(ended_at, ''), COALESCE(month, ''), \
         turn_count, human_turns, user_words, assistant_words, expletive_count \
         FROM sessions {where_sql} {order_sql} LIMIT ? OFFSET ?"
    );
    let mut query_vals = vals;
    query_vals.push(Value::Integer(limit as i64));
    query_vals.push(Value::Integer(offset as i64));

    let mut stmt = conn.prepare(&list_sql)?;
    let rows = stmt.query_map(params_from_iter(query_vals.iter()), |r| {
        Ok(SearchItem::Session(SessionSummary {
            id: r.get(0)?,
            runtime: r.get(1)?,
            repo: r.get(2)?,
            is_subagent: r.get::<_, i64>(3)? != 0,
            parent_id: r.get(4)?,
            title: r.get(5)?,
            model: r.get(6)?,
            started_at: r.get(7)?,
            ended_at: r.get(8)?,
            month: r.get(9)?,
            turn_count: r.get(10)?,
            human_turns: r.get(11)?,
            user_words: r.get(12)?,
            assistant_words: r.get(13)?,
            expletive_count: r.get(14)?,
        }))
    })?;
    let mut items = Vec::with_capacity(limit);
    for row in rows {
        items.push(row?);
    }

    Ok(SearchResponse {
        mode: "sessions",
        total: total.max(0) as usize,
        limit,
        offset,
        built_at: built_at.to_string(),
        items,
    })
}

#[allow(clippy::too_many_arguments)]
fn search_turns(
    conn: &Connection,
    built_at: &str,
    fts_query: Option<&str>,
    repo: Option<&str>,
    runtime: Option<&str>,
    month: Option<&str>,
    hour: Option<u8>,
    expletive: Option<&str>,
    human_only: bool,
    include_subagents: bool,
    sort: &str,
    limit: usize,
    offset: usize,
) -> Result<SearchResponse, TranscriptsError> {
    let mut clauses: Vec<&'static str> = Vec::new();
    let mut vals: Vec<Value> = Vec::new();

    if let Some(q) = fts_query {
        clauses.push("turns_fts MATCH ?");
        vals.push(Value::Text(q.to_string()));
    }
    if let Some(r) = repo {
        clauses.push("t.repo = ?");
        vals.push(Value::Text(r.to_string()));
    }
    if let Some(rt) = runtime {
        if rt == "other" {
            clauses.push("t.runtime NOT IN ('claude', 'codex', 'antigravity')");
        } else {
            clauses.push("t.runtime = ?");
            vals.push(Value::Text(rt.to_string()));
        }
    }
    if let Some(m) = month {
        clauses.push("t.month = ?");
        vals.push(Value::Text(m.to_string()));
    }
    if let Some(h) = hour {
        clauses.push("t.hour_ct = ?");
        vals.push(Value::Integer(i64::from(h)));
        // By-hour clock reflects Derek's prompts unless full dialogue was explicitly requested with q.
        if fts_query.is_none() {
            clauses.push("t.is_human = 1");
        }
    }
    if let Some(exp) = expletive {
        clauses.push("t.is_human = 1");
        if exp == "any" {
            clauses.push("t.expletives != ''");
        } else {
            clauses.push("instr(t.expletives, ?) > 0");
            vals.push(Value::Text(format!(",{exp},")));
        }
    } else if human_only {
        clauses.push("t.is_human = 1");
    }
    if !include_subagents {
        clauses.push("t.is_subagent = 0");
    }

    let from_sql = if fts_query.is_some() {
        "FROM turns_fts JOIN turns t ON t.id = turns_fts.rowid JOIN sessions s ON s.id = t.session_id"
    } else {
        "FROM turns t JOIN sessions s ON s.id = t.session_id"
    };
    let where_sql = if clauses.is_empty() {
        String::new()
    } else {
        format!("WHERE {}", clauses.join(" AND "))
    };

    let count_sql = format!("SELECT COUNT(*) {from_sql} {where_sql}");
    let total: i64 = conn.query_row(&count_sql, params_from_iter(vals.iter()), |r| r.get(0))?;

    let snippet_expr = if fts_query.is_some() {
        "snippet(turns_fts, 0, '\u{001e}', '\u{001f}', '…', 26)"
    } else if expletive.is_some() {
        "t.text"
    } else {
        "substr(t.text, 1, 320)"
    };
    let order_sql = match (sort, fts_query.is_some()) {
        ("oldest", _) => "ORDER BY t.timestamp ASC, t.id ASC",
        ("relevance", true) => "ORDER BY bm25(turns_fts), t.timestamp DESC",
        _ => "ORDER BY t.timestamp DESC, t.id DESC",
    };

    let list_sql = format!(
        "SELECT t.id, t.session_id, t.seq, t.role, t.origin, t.is_human, \
         COALESCE(t.timestamp, ''), t.hour_ct, t.repo, t.runtime, t.is_subagent, \
         s.title, t.expletives, {snippet_expr}, s.turn_count \
         {from_sql} {where_sql} {order_sql} LIMIT ? OFFSET ?"
    );
    let mut query_vals = vals;
    query_vals.push(Value::Integer(limit as i64));
    query_vals.push(Value::Integer(offset as i64));

    let mut stmt = conn.prepare(&list_sql)?;
    // seq includes gaps where tool calls used to be. Count published messages
    // only for a hit in a conversation long enough to need a second page.
    let mut earlier = conn.prepare(
        "SELECT count(*) FROM turns WHERE session_id=?1 AND (seq,id)<(?2,?3)",
    )?;
    let exp_family = if fts_query.is_none() { expletive } else { None };
    let rows = stmt.query_map(params_from_iter(query_vals.iter()), |r| {
        let raw_exp: String = r.get(12)?;
        let raw_snip: String = r.get(13)?;
        let snippet = match exp_family {
            Some(fam) => expletive_snippet(&raw_snip, fam),
            None => raw_snip,
        };
        let id: i64 = r.get(0)?;
        let session_id: String = r.get(1)?;
        let seq: i64 = r.get(2)?;
        let position = if r.get::<_, i64>(14)? > crate::web::SESSION_PAGE_TURNS as i64 {
            earlier.query_row((&session_id, seq, id), |row| row.get::<_, i64>(0))? as usize
        } else {
            0
        };
        Ok(SearchItem::Turn(TurnHit {
            id,
            permalink: crate::web::turn_path(&session_id, seq, position),
            session_id,
            seq,
            role: r.get(3)?,
            origin: r.get(4)?,
            is_human: r.get::<_, i64>(5)? != 0,
            timestamp: r.get(6)?,
            hour_ct: r.get(7)?,
            repo: r.get(8)?,
            runtime: r.get(9)?,
            is_subagent: r.get::<_, i64>(10)? != 0,
            session_title: r.get(11)?,
            expletives: parse_expletive_tags(&raw_exp),
            snippet,
        }))
    })?;
    let mut items = Vec::with_capacity(limit);
    for row in rows {
        items.push(row?);
    }

    Ok(SearchResponse {
        mode: "turns",
        total: total.max(0) as usize,
        limit,
        offset,
        built_at: built_at.to_string(),
        items,
    })
}

pub(crate) fn fetch_session(
    path: &Path,
    id: &str,
    offset: usize,
    limit: usize,
) -> Result<Option<SessionResponse>, TranscriptsError> {
    let conn = open_readonly(path)?;
    let limit = limit.clamp(1, MAX_SESSION_TURNS);
    let offset = offset.min(MAX_OFFSET);

    let session: Option<SessionSummary> = conn
        .query_row(
            "SELECT id, runtime, repo, is_subagent, parent_id, title, COALESCE(model, ''), \
             COALESCE(started_at, ''), COALESCE(ended_at, ''), COALESCE(month, ''), \
             turn_count, human_turns, user_words, assistant_words, expletive_count \
             FROM sessions WHERE id = ?1",
            [id],
            |r| {
                Ok(SessionSummary {
                    id: r.get(0)?,
                    runtime: r.get(1)?,
                    repo: r.get(2)?,
                    is_subagent: r.get::<_, i64>(3)? != 0,
                    parent_id: r.get(4)?,
                    title: r.get(5)?,
                    model: r.get(6)?,
                    started_at: r.get(7)?,
                    ended_at: r.get(8)?,
                    month: r.get(9)?,
                    turn_count: r.get(10)?,
                    human_turns: r.get(11)?,
                    user_words: r.get(12)?,
                    assistant_words: r.get(13)?,
                    expletive_count: r.get(14)?,
                })
            },
        )
        .optional()?;

    let Some(session) = session else {
        return Ok(None);
    };

    let parent: Option<SessionRef> = match &session.parent_id {
        Some(pid) => conn
            .query_row(
                "SELECT id, title, runtime, turn_count, COALESCE(started_at, '') \
                 FROM sessions WHERE id = ?1",
                [pid],
                |r| {
                    Ok(SessionRef {
                        id: r.get(0)?,
                        title: r.get(1)?,
                        runtime: r.get(2)?,
                        turn_count: r.get(3)?,
                        started_at: r.get(4)?,
                    })
                },
            )
            .optional()?,
        None => None,
    };

    let mut cstmt = conn.prepare(
        "SELECT id, title, runtime, turn_count, COALESCE(started_at, '') \
         FROM sessions WHERE parent_id = ?1 ORDER BY started_at ASC LIMIT 200",
    )?;
    let children: Vec<SessionRef> = cstmt
        .query_map([id], |r| {
            Ok(SessionRef {
                id: r.get(0)?,
                title: r.get(1)?,
                runtime: r.get(2)?,
                turn_count: r.get(3)?,
                started_at: r.get(4)?,
            })
        })?
        .collect::<Result<Vec<_>, _>>()?;

    let total_turns: i64 = conn.query_row(
        "SELECT COUNT(*) FROM turns WHERE session_id = ?1",
        [id],
        |r| r.get(0),
    )?;

    let mut tstmt = conn.prepare(
        "SELECT id, seq, role, origin, is_human, COALESCE(timestamp, ''), hour_ct, expletives, text \
         FROM turns WHERE session_id = ?1 ORDER BY seq ASC, id ASC LIMIT ?2 OFFSET ?3",
    )?;
    let turns: Vec<SessionTurn> = tstmt
        .query_map(
            rusqlite::params![id, limit as i64, offset as i64],
            |r| {
                let raw_exp: String = r.get(7)?;
                Ok(SessionTurn {
                    id: r.get(0)?,
                    seq: r.get(1)?,
                    role: r.get(2)?,
                    origin: r.get(3)?,
                    is_human: r.get::<_, i64>(4)? != 0,
                    timestamp: r.get(5)?,
                    hour_ct: r.get(6)?,
                    expletives: parse_expletive_tags(&raw_exp),
                    text: r.get(8)?,
                })
            },
        )?
        .collect::<Result<Vec<_>, _>>()?;

    Ok(Some(SessionResponse {
        session,
        parent,
        children,
        total_turns,
        offset,
        limit,
        turns,
    }))
}

pub(crate) fn default_session_limit() -> usize {
    DEFAULT_SESSION_TURNS
}

#[derive(Debug, Clone)]
pub(crate) struct RepoCount {
    pub repo: String,
    pub sessions: i64,
    pub latest_at: String,
}

#[derive(Debug)]
pub(crate) struct ArchivePage {
    pub repo: Option<String>,
    pub repos: Vec<RepoCount>,
    pub total_sessions: usize,
    pub page: usize,
    pub total_pages: usize,
    pub built_at: String,
    pub items: Vec<SessionSummary>,
}

#[derive(Debug)]
pub(crate) struct SitemapSession {
    pub id: String,
    pub lastmod: String,
}

#[derive(Debug)]
pub(crate) struct SitemapData {
    pub built_at: String,
    pub repos: Vec<RepoCount>,
    pub sessions: Vec<SitemapSession>,
}

fn query_repos(conn: &Connection) -> Result<Vec<RepoCount>, TranscriptsError> {
    let mut stmt = conn.prepare(
        "SELECT repo, COUNT(*), \
         COALESCE(MAX(COALESCE(NULLIF(ended_at, ''), started_at, '')), '') \
         FROM sessions GROUP BY repo ORDER BY COUNT(*) DESC, repo ASC",
    )?;
    let rows = stmt.query_map([], |r| {
        Ok(RepoCount {
            repo: r.get(0)?,
            sessions: r.get(1)?,
            latest_at: r.get(2)?,
        })
    })?;
    let mut out = Vec::new();
    for row in rows {
        out.push(row?);
    }
    Ok(out)
}

pub(crate) fn fetch_archive_page(
    path: &Path,
    built_at: &str,
    repo: Option<&str>,
    page: usize,
    per_page: usize,
) -> Result<Option<ArchivePage>, TranscriptsError> {
    if page == 0 || per_page == 0 {
        return Ok(None);
    }
    let conn = open_readonly(path)?;
    let repos = query_repos(&conn)?;

    let total_sessions: usize = match repo {
        Some(target) => match repos.iter().find(|r| r.repo == target) {
            Some(found) => found.sessions.max(0) as usize,
            None => return Ok(None),
        },
        None => repos
            .iter()
            .map(|r| r.sessions.max(0) as usize)
            .sum(),
    };

    let total_pages = total_sessions.div_ceil(per_page).max(1);
    if page > total_pages {
        return Ok(None);
    }
    let offset = (page - 1).saturating_mul(per_page);

    let (sql, vals): (&str, Vec<Value>) = match repo {
        Some(r) => (
            "SELECT id, runtime, repo, is_subagent, parent_id, title, COALESCE(model, ''), \
             COALESCE(started_at, ''), COALESCE(ended_at, ''), COALESCE(month, ''), \
             turn_count, human_turns, user_words, assistant_words, expletive_count \
             FROM sessions WHERE repo = ? ORDER BY started_at DESC, id DESC LIMIT ? OFFSET ?",
            vec![
                Value::Text(r.to_string()),
                Value::Integer(per_page as i64),
                Value::Integer(offset as i64),
            ],
        ),
        None => (
            "SELECT id, runtime, repo, is_subagent, parent_id, title, COALESCE(model, ''), \
             COALESCE(started_at, ''), COALESCE(ended_at, ''), COALESCE(month, ''), \
             turn_count, human_turns, user_words, assistant_words, expletive_count \
             FROM sessions ORDER BY started_at DESC, id DESC LIMIT ? OFFSET ?",
            vec![
                Value::Integer(per_page as i64),
                Value::Integer(offset as i64),
            ],
        ),
    };

    let mut stmt = conn.prepare(sql)?;
    let rows = stmt.query_map(params_from_iter(vals.iter()), |r| {
        Ok(SessionSummary {
            id: r.get(0)?,
            runtime: r.get(1)?,
            repo: r.get(2)?,
            is_subagent: r.get::<_, i64>(3)? != 0,
            parent_id: r.get(4)?,
            title: r.get(5)?,
            model: r.get(6)?,
            started_at: r.get(7)?,
            ended_at: r.get(8)?,
            month: r.get(9)?,
            turn_count: r.get(10)?,
            human_turns: r.get(11)?,
            user_words: r.get(12)?,
            assistant_words: r.get(13)?,
            expletive_count: r.get(14)?,
        })
    })?;
    let mut items = Vec::with_capacity(per_page.min(total_sessions));
    for row in rows {
        items.push(row?);
    }

    Ok(Some(ArchivePage {
        repo: repo.map(str::to_string),
        repos,
        total_sessions,
        page,
        total_pages,
        built_at: built_at.to_string(),
        items,
    }))
}

pub(crate) fn fetch_sitemap_data(
    path: &Path,
    built_at: &str,
    max_sessions: usize,
) -> Result<SitemapData, TranscriptsError> {
    let conn = open_readonly(path)?;
    let repos = query_repos(&conn)?;
    let mut stmt = conn.prepare(
        "SELECT id, COALESCE(NULLIF(ended_at, ''), started_at, '') \
         FROM sessions ORDER BY is_subagent ASC, started_at DESC, id DESC LIMIT ?1",
    )?;
    let rows = stmt.query_map([max_sessions as i64], |r| {
        Ok(SitemapSession {
            id: r.get(0)?,
            lastmod: r.get(1)?,
        })
    })?;
    let mut sessions = Vec::new();
    for row in rows {
        sessions.push(row?);
    }
    Ok(SitemapData {
        built_at: built_at.to_string(),
        repos,
        sessions,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn fts_sanitizer_handles_hostile_input() {
        assert_eq!(sanitize_fts_query("   "), None);
        assert_eq!(sanitize_fts_query("\"\" () :::"), None);
        assert_eq!(
            sanitize_fts_query("bend radii"),
            Some("\"bend\"* AND \"radii\"*".into())
        );
        assert_eq!(
            sanitize_fts_query("\"what the hell\" OR NOT"),
            Some("\"what the hell\" AND \"OR\" AND \"NOT\"*".into())
        );
        assert_eq!(
            sanitize_fts_query("derekbreden.com/transcripts"),
            Some("\"derekbreden\"* AND \"com\"* AND \"transcripts\"*".into())
        );
    }

    #[test]
    fn expletive_snippet_centers_on_deep_match() {
        let long = format!(
            "[Attached: Screenshot 1.png] {} how piss poorly designed this is {}",
            "word ".repeat(90),
            "tail ".repeat(40)
        );
        let snip = expletive_snippet(&long, "other");
        assert!(snip.contains("\u{001e}piss\u{001f}"), "{snip}");
        assert!(snip.starts_with('…'));
        assert!(snip.len() < 400, "len={}", snip.len());
    }
}
