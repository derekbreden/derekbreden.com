//! Live read-only search, server-rendered pages, and XML sitemap over Derek's scrubbed
//! AI conversations.
//!
//! Each `door` machine mirrors `transcripts/latest.db.zst` (verified against
//! `transcripts/manifest.json`) from object storage into its local data directory and serves
//! `/transcripts/api/*`, `/transcripts/s/*`, `/transcripts/archive/`, `/transcripts/repo/*`,
//! `/transcripts/sitemap.xml` and the recordings listed by the active archive.

#![forbid(unsafe_code)]

mod audio;
mod query;
mod sync;
mod web;

use std::path::PathBuf;
use std::sync::{Arc, OnceLock, RwLock};
use std::time::Duration;

use axum::extract::{Query, State};
use axum::http::header::{CACHE_CONTROL, CONTENT_TYPE, HeaderName, RETRY_AFTER};
use axum::http::{HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use axum::routing::get;
use axum::{Json, Router};
use object_store::ObjectStore;
use serde::Deserialize;
use tokio::sync::watch;

use crate::query::{SearchParams, default_session_limit, fetch_session, run_search, validate_and_read_meta};
use crate::sync::{LiveDb, load_existing, spawn_poller};

const X_ROBOTS_TAG: HeaderName = HeaderName::from_static("x-robots-tag");

/// Returns `true` for request paths answered dynamically by [`Transcripts::router`].
pub fn handles_path(path: &str) -> bool {
    path.starts_with("/transcripts/api/")
        || path.starts_with("/transcripts/audio/")
        || path.starts_with("/transcripts/s/")
        || path == "/transcripts/archive"
        || path == "/transcripts/archive/"
        || path.starts_with("/transcripts/repo/")
        || path == "/transcripts/sitemap.xml"
}

#[derive(Debug, thiserror::Error)]
pub enum TranscriptsError {
    #[error("database: {0}")]
    Db(#[from] rusqlite::Error),
    #[error("object store: {0}")]
    Store(#[from] object_store::Error),
    #[error("io: {0}")]
    Io(#[from] std::io::Error),
    #[error("invalid transcript database: {0}")]
    InvalidDb(String),
    #[error("invalid transcript manifest: {0}")]
    InvalidManifest(String),
    #[error("background task: {0}")]
    Task(String),
}

#[derive(Debug, Clone)]
pub struct TranscriptsOptions {
    pub dir: PathBuf,
    pub prefix: String,
    pub poll: Duration,
    /// Canonical scheme + host used in `<link rel="canonical">`, JSON-LD, and `sitemap.xml`
    /// (e.g. `https://derekbreden.com`).
    pub base_url: String,
    /// Optional markup inserted before `</body>` on rendered HTML pages (e.g. the hand recorder).
    pub html_insert: Option<String>,
}

impl TranscriptsOptions {
    pub fn new(dir: impl Into<PathBuf>, prefix: impl Into<String>) -> Self {
        Self {
            dir: dir.into(),
            prefix: prefix.into(),
            poll: Duration::from_secs(300),
            base_url: "https://derekbreden.com".to_string(),
            html_insert: None,
        }
    }
}

pub struct Transcripts {
    live: Arc<RwLock<Option<LiveDb>>>,
    audio: Option<audio::Source>,
    shutdown: watch::Sender<bool>,
    pub(crate) base_url: String,
    pub(crate) html_insert: Option<String>,
}

impl Transcripts {
    /// Opens any cached database on disk and starts polling `store` for updates.
    pub async fn start(
        store: Arc<dyn ObjectStore>,
        options: TranscriptsOptions,
    ) -> Result<Arc<Self>, TranscriptsError> {
        let dir = options.dir.clone();
        let initial = tokio::task::spawn_blocking(move || {
            let _ = std::fs::create_dir_all(&dir);
            load_existing(&dir)
        })
        .await
        .map_err(|e| TranscriptsError::Task(e.to_string()))?;

        if let Some(db) = &initial {
            tracing::info!(sha = &db.sha256[..12], "serving cached transcripts archive from disk");
        }

        let live = Arc::new(RwLock::new(initial));
        let audio = audio::Source::new(store.clone(), &options.prefix);
        let (shutdown_tx, shutdown_rx) = watch::channel(false);
        spawn_poller(
            store,
            options.prefix,
            options.dir,
            live.clone(),
            options.poll.max(Duration::from_secs(10)),
            shutdown_rx,
        );
        Ok(Arc::new(Self {
            live,
            audio,
            shutdown: shutdown_tx,
            base_url: options.base_url.trim_end_matches('/').to_string(),
            html_insert: options.html_insert,
        }))
    }

    /// Opens a single local SQLite file without object-storage polling. Useful for tests and local preview.
    pub fn from_file(path: PathBuf) -> Result<Arc<Self>, TranscriptsError> {
        let meta = validate_and_read_meta(&path)?;
        let live = Arc::new(RwLock::new(Some(LiveDb {
            sha256: "0".repeat(64),
            path,
            built_at: meta.built_at,
            stats_json: meta.stats_json,
            recordings: meta.recordings,
            sitemap: Arc::new(OnceLock::new()),
        })));
        let (shutdown_tx, _) = watch::channel(false);
        Ok(Arc::new(Self {
            live,
            audio: None,
            shutdown: shutdown_tx,
            base_url: "https://derekbreden.com".to_string(),
            html_insert: None,
        }))
    }

    /// Stops the background poller.
    pub fn shutdown(&self) {
        let _ = self.shutdown.send(true);
    }

    /// Axum router answering `/transcripts/api/*`, server-rendered session and archive pages,
    /// and `/transcripts/sitemap.xml`.
    pub fn router(self: &Arc<Self>) -> Router {
        Router::new()
            .route("/transcripts/api/stats", get(handle_stats))
            .route("/transcripts/api/search", get(handle_search))
            .route("/transcripts/api/session", get(handle_session))
            .route("/transcripts/audio/{*rest}", get(audio::serve))
            .route("/transcripts/s/{runtime}/{*rest}", get(web::handle_session_page))
            .route("/transcripts/archive", get(web::handle_archive_redirect))
            .route("/transcripts/archive/", get(web::handle_archive_page))
            .route("/transcripts/repo/{repo}", get(web::handle_repo_redirect))
            .route("/transcripts/repo/{repo}/", get(web::handle_repo_page))
            .route("/transcripts/sitemap.xml", get(web::handle_sitemap))
            .fallback(web::handle_not_found)
            .with_state(self.clone())
    }

    pub(crate) fn current(&self) -> Option<LiveDb> {
        self.live.read().unwrap_or_else(|e| e.into_inner()).clone()
    }
}

fn unavailable() -> Response {
    let mut resp = (
        StatusCode::SERVICE_UNAVAILABLE,
        Json(serde_json::json!({ "error": "transcripts archive is syncing" })),
    )
        .into_response();
    resp.headers_mut()
        .insert(RETRY_AFTER, HeaderValue::from_static("5"));
    resp.headers_mut()
        .insert(CACHE_CONTROL, HeaderValue::from_static("no-store"));
    resp
}

fn server_error(msg: &str) -> Response {
    let mut resp = (
        StatusCode::INTERNAL_SERVER_ERROR,
        Json(serde_json::json!({ "error": msg })),
    )
        .into_response();
    resp.headers_mut()
        .insert(CACHE_CONTROL, HeaderValue::from_static("no-store"));
    resp
}

fn noindex_api(mut resp: Response) -> Response {
    // Allow crawlers to fetch the JSON API when rendering `/transcripts/`, while keeping raw
    // API endpoints out of search results.
    resp.headers_mut()
        .insert(X_ROBOTS_TAG, HeaderValue::from_static("noindex"));
    resp
}

async fn handle_stats(State(state): State<Arc<Transcripts>>) -> Response {
    let Some(db) = state.current() else {
        return noindex_api(unavailable());
    };
    let mut resp = (StatusCode::OK, db.stats_json).into_response();
    resp.headers_mut().insert(
        CONTENT_TYPE,
        HeaderValue::from_static("application/json; charset=utf-8"),
    );
    resp.headers_mut()
        .insert(CACHE_CONTROL, HeaderValue::from_static("public, max-age=120"));
    noindex_api(resp)
}

#[derive(Debug, Deserialize)]
struct SearchQuery {
    q: Option<String>,
    repo: Option<String>,
    runtime: Option<String>,
    month: Option<String>,
    hour: Option<String>,
    expletive: Option<String>,
    scope: Option<String>,
    subagents: Option<String>,
    sort: Option<String>,
    limit: Option<String>,
    offset: Option<String>,
}

async fn handle_search(
    State(state): State<Arc<Transcripts>>,
    Query(raw): Query<SearchQuery>,
) -> Response {
    let Some(db) = state.current() else {
        return noindex_api(unavailable());
    };

    let params = SearchParams {
        q: raw.q,
        repo: raw.repo,
        runtime: raw.runtime,
        month: raw.month,
        hour: raw.hour.as_deref().and_then(|s| s.parse::<u8>().ok()),
        expletive: raw.expletive,
        scope: raw.scope,
        subagents: raw.subagents.as_deref().map(|s| s != "0" && s != "false"),
        sort: raw.sort,
        limit: raw.limit.as_deref().and_then(|s| s.parse::<usize>().ok()),
        offset: raw.offset.as_deref().and_then(|s| s.parse::<usize>().ok()),
    };

    let path = db.path.clone();
    let built_at = db.built_at.clone();
    let result = tokio::task::spawn_blocking(move || run_search(&path, &built_at, &params)).await;
    match result {
        Ok(Ok(payload)) => {
            let mut resp = Json(payload).into_response();
            resp.headers_mut()
                .insert(CACHE_CONTROL, HeaderValue::from_static("public, max-age=30"));
            noindex_api(resp)
        }
        Ok(Err(error)) => {
            tracing::warn!(%error, "transcript search failed");
            noindex_api(server_error("search query failed"))
        }
        Err(error) => {
            tracing::warn!(%error, "transcript search task failed");
            noindex_api(server_error("search task failed"))
        }
    }
}

#[derive(Debug, Deserialize)]
struct SessionQuery {
    id: Option<String>,
    offset: Option<String>,
    limit: Option<String>,
}

async fn handle_session(
    State(state): State<Arc<Transcripts>>,
    Query(raw): Query<SessionQuery>,
) -> Response {
    let Some(db) = state.current() else {
        return noindex_api(unavailable());
    };
    let Some(id) = raw.id.as_deref().map(str::trim).filter(|s| !s.is_empty() && s.len() <= 200) else {
        return noindex_api(
            (
                StatusCode::BAD_REQUEST,
                Json(serde_json::json!({ "error": "missing session id" })),
            )
                .into_response(),
        );
    };
    let id_owned = id.to_string();
    let offset = raw
        .offset
        .as_deref()
        .and_then(|s| s.parse::<usize>().ok())
        .unwrap_or(0);
    let limit = raw
        .limit
        .as_deref()
        .and_then(|s| s.parse::<usize>().ok())
        .unwrap_or_else(default_session_limit);

    let path = db.path.clone();
    let result =
        tokio::task::spawn_blocking(move || fetch_session(&path, &id_owned, offset, limit)).await;
    match result {
        Ok(Ok(Some(payload))) => {
            let mut resp = Json(payload).into_response();
            resp.headers_mut()
                .insert(CACHE_CONTROL, HeaderValue::from_static("public, max-age=120"));
            noindex_api(resp)
        }
        Ok(Ok(None)) => noindex_api(
            (
                StatusCode::NOT_FOUND,
                Json(serde_json::json!({ "error": "session not found" })),
            )
                .into_response(),
        ),
        Ok(Err(error)) => {
            tracing::warn!(%error, "session read failed");
            noindex_api(server_error("session lookup failed"))
        }
        Err(error) => {
            tracing::warn!(%error, "session read task failed");
            noindex_api(server_error("session task failed"))
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use axum::body::Body;
    use http::Request;
    use http_body_util::BodyExt;
    use object_store::ObjectStoreExt;
    use object_store::memory::InMemory;
    use rusqlite::Connection;
    use sha2::{Digest, Sha256};
    use tower::ServiceExt;

    pub(super) fn make_fixture_db(path: &std::path::Path) {
        let conn = Connection::open(path).unwrap();
        conn.execute_batch(
            "
            CREATE TABLE meta (k TEXT PRIMARY KEY, v TEXT NOT NULL);
            CREATE TABLE sessions (
                id TEXT PRIMARY KEY, runtime TEXT NOT NULL, repo TEXT NOT NULL,
                is_subagent INTEGER NOT NULL, parent_id TEXT, title TEXT NOT NULL,
                model TEXT, started_at TEXT, ended_at TEXT, month TEXT,
                turn_count INTEGER NOT NULL, human_turns INTEGER NOT NULL,
                user_words INTEGER NOT NULL, assistant_words INTEGER NOT NULL,
                expletive_count INTEGER NOT NULL
            );
            CREATE TABLE turns (
                id INTEGER PRIMARY KEY, session_id TEXT NOT NULL, seq INTEGER NOT NULL,
                role TEXT NOT NULL, origin TEXT NOT NULL, is_human INTEGER NOT NULL,
                timestamp TEXT, hour_ct INTEGER, month TEXT, repo TEXT NOT NULL,
                runtime TEXT NOT NULL, is_subagent INTEGER NOT NULL,
                expletives TEXT NOT NULL, text TEXT NOT NULL
            );
            CREATE VIRTUAL TABLE turns_fts USING fts5(
                text, content='turns', content_rowid='id', tokenize='porter unicode61 remove_diacritics 2'
            );
            INSERT INTO meta VALUES ('schema_version', '1');
            INSERT INTO meta VALUES ('built_at', '2026-12-22T09:00:00Z');
            INSERT INTO meta VALUES ('stats_json', '{\"totals\":{\"sessions\":2},\"expletives\":{\"total\":1}}');
            INSERT INTO sessions VALUES (
                'codex:s1', 'codex', 'homesodamachine', 0, NULL, 'Printer 2', 'gpt-6.3',
                '2026-10-02T06:10:00Z', '2026-10-02T07:00:00Z', '2026-10', 2, 1, 12, 20, 1
            );
            INSERT INTO sessions VALUES (
                'codex:s2', 'codex', 'homesodamachine', 1, 'codex:s1', 'Subagent check', 'gpt-6.3',
                '2026-10-02T06:20:00Z', '2026-10-02T06:30:00Z', '2026-10', 1, 0, 5, 10, 0
            );
            INSERT INTO sessions VALUES (
                'markdown:may24chats/What is a bluff?', 'markdown', 'homesodamachine', 0, NULL,
                'What is a bluff?', '', '2026-05-24T12:00:00Z', '2026-05-24T12:15:00Z', '2026-05',
                1, 1, 8, 0, 0
            );
            INSERT INTO sessions VALUES (
                'claude:abc-123/agent-ff00', 'claude', 'bomcad', 1, NULL,
                'Agent check', 'claude-opus', '2026-11-01T10:00:00Z', '2026-11-01T10:05:00Z', '2026-11',
                1, 0, 4, 9, 0
            );
            INSERT INTO turns VALUES (
                1, 'codex:s1', 1, 'user', 'human', 1, '2026-10-02T06:10:00Z', 1, '2026-10',
                'homesodamachine', 'codex', 0, ',fuck,', 'What the actual fuck happened to the bend radius?'
            );
            INSERT INTO turns VALUES (
                2, 'codex:s1', 2, 'assistant', 'assistant', 0, '2026-10-02T06:11:00Z', 1, '2026-10',
                'homesodamachine', 'codex', 0, '', 'The fillet collapsed when the wall thickened.'
            );
            INSERT INTO turns VALUES (
                3, 'codex:s2', 1, 'assistant', 'assistant', 0, '2026-10-02T06:21:00Z', 1, '2026-10',
                'homesodamachine', 'codex', 1, '', 'Verified fillet clearance at 1.2 mm.'
            );
            INSERT INTO turns VALUES (
                4, 'markdown:may24chats/What is a bluff?', 1, 'user', 'human', 1, '2026-05-24T12:00:00Z', 7, '2026-05',
                'homesodamachine', 'markdown', 0, '', 'Wait: what counts as a bluff in five-handed Pitch?'
            );
            INSERT INTO turns VALUES (
                5, 'claude:abc-123/agent-ff00', 1, 'assistant', 'assistant', 0, '2026-11-01T10:01:00Z', 5, '2026-11',
                'bomcad', 'claude', 1, '', '```rust\nlet x = 1 < 2;\n```'
            );
            INSERT INTO turns_fts(turns_fts) VALUES('rebuild');
            ",
        )
        .unwrap();
    }

    async fn json_get(router: &Router, uri: &str) -> (StatusCode, serde_json::Value) {
        let resp = router
            .clone()
            .oneshot(Request::builder().uri(uri).body(Body::empty()).unwrap())
            .await
            .unwrap();
        let status = resp.status();
        let bytes = resp.into_body().collect().await.unwrap().to_bytes();
        let body = serde_json::from_slice(&bytes).unwrap();
        (status, body)
    }

    #[tokio::test]
    async fn serves_stats_search_filters_and_session_tree() {
        let dir = tempfile::tempdir().unwrap();
        let db = dir.path().join("fixture.sqlite3");
        make_fixture_db(&db);
        let svc = Transcripts::from_file(db).unwrap();
        let router = svc.router();

        let (st, stats) = json_get(&router, "/transcripts/api/stats").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(stats["totals"]["sessions"], 2);

        let (st, browse) = json_get(&router, "/transcripts/api/search?repo=homesodamachine").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(browse["mode"], "sessions");
        assert_eq!(browse["total"], 3);

        let (st, fts) = json_get(&router, "/transcripts/api/search?q=bend+radius").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(fts["mode"], "turns");
        assert_eq!(fts["total"], 1);
        assert_eq!(fts["items"][0]["session_id"], "codex:s1");
        assert_eq!(fts["items"][0]["permalink"], "/transcripts/s/codex/s1#turn-1");

        // Hostile punctuation and FTS keywords must not fail.
        let (st, hostile_kw) = json_get(&router, "/transcripts/api/search?q=%22%22%20OR%20(((:::").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(hostile_kw["mode"], "turns");
        assert_eq!(hostile_kw["total"], 0);

        let (st, hostile_punct) = json_get(&router, "/transcripts/api/search?q=%22%22%20(((:::").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(hostile_punct["mode"], "sessions");

        let (st, exp) = json_get(&router, "/transcripts/api/search?expletive=fuck").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(exp["total"], 1);
        assert_eq!(exp["items"][0]["expletives"][0], "fuck");

        let (st, sess) = json_get(&router, "/transcripts/api/session?id=codex:s1").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(sess["children"].as_array().unwrap().len(), 1);
        assert_eq!(sess["turns"].as_array().unwrap().len(), 2);

        // API endpoints carry X-Robots-Tag: noindex so crawlers can render `/transcripts/`
        // without indexing raw JSON responses.
        let api_resp = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/api/stats")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(
            api_resp.headers().get("x-robots-tag").unwrap(),
            "noindex"
        );
    }

    #[tokio::test]
    async fn serves_ssr_session_archive_repo_and_sitemap() {
        let dir = tempfile::tempdir().unwrap();
        let db = dir.path().join("fixture.sqlite3");
        make_fixture_db(&db);
        let svc = Transcripts::from_file(db).unwrap();
        let router = svc.router();

        // Standard session page
        let resp = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/s1")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(resp.status(), StatusCode::OK);
        let etag = resp.headers().get("etag").unwrap().clone();
        let body = String::from_utf8(
            resp.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(body.contains("<link rel=\"canonical\" href=\"https://derekbreden.com/transcripts/s/codex/s1\">"));
        assert!(body.contains("<h1>Printer 2</h1>"));
        assert!(body.contains("The fillet collapsed when the wall thickened."));
        assert!(body.contains("/transcripts/s/codex/s2"));
        assert!(body.contains("application/ld+json"));

        // Conditional GET returns 304 Not Modified
        let not_mod = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/s1")
                    .header("if-none-match", etag)
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(not_mod.status(), StatusCode::NOT_MODIFIED);

        // Percent-encoded question mark and spaces in markdown ID
        let md = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/markdown/may24chats/What%20is%20a%20bluff%3F")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(md.status(), StatusCode::OK);
        let md_body = String::from_utf8(
            md.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(md_body.contains("five-handed Pitch"));

        // Nested slash subagent ID with code block HTML escaping
        let sub = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/claude/abc-123/agent-ff00")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(sub.status(), StatusCode::OK);
        let sub_body = String::from_utf8(
            sub.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(sub_body.contains("<pre><code>let x = 1 &lt; 2;</code></pre>"));

        // ?page=1 redirects permanently to bare URL; out-of-range page is 404
        let p1 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/s1?page=1")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(p1.status(), StatusCode::MOVED_PERMANENTLY);
        assert_eq!(p1.headers().get("location").unwrap(), "/transcripts/s/codex/s1");

        let p9 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/s1?page=9")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(p9.status(), StatusCode::NOT_FOUND);

        // Archive and repo pages + redirects + 404
        let arch_redir = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/archive")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(arch_redir.status(), StatusCode::MOVED_PERMANENTLY);
        assert_eq!(arch_redir.headers().get("location").unwrap(), "/transcripts/archive/");

        let arch = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/archive/")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(arch.status(), StatusCode::OK);
        let arch_body = String::from_utf8(
            arch.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(arch_body.contains("/transcripts/s/codex/s1"));
        assert!(arch_body.contains("/transcripts/repo/bomcad/"));

        let repo_ok = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/repo/bomcad/")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(repo_ok.status(), StatusCode::OK);

        let repo_404 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/repo/nope/")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(repo_404.status(), StatusCode::NOT_FOUND);

        // Dynamic XML sitemap + gzip compression
        let sm = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/sitemap.xml")
                    .header("accept-encoding", "gzip")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(sm.status(), StatusCode::OK);
        assert_eq!(
            sm.headers().get("content-type").unwrap(),
            "application/xml; charset=utf-8"
        );
        assert_eq!(sm.headers().get("content-encoding").unwrap(), "gzip");
        let packed = sm.into_body().collect().await.unwrap().to_bytes();
        let mut xml = String::new();
        std::io::Read::read_to_string(
            &mut flate2::read::GzDecoder::new(&packed[..]),
            &mut xml,
        )
        .unwrap();
        assert!(xml.contains("<loc>https://derekbreden.com/transcripts/</loc>"));
        assert!(xml.contains("<loc>https://derekbreden.com/transcripts/archive/</loc>"));
        assert!(xml.contains("<loc>https://derekbreden.com/transcripts/repo/homesodamachine/</loc>"));
        assert!(xml.contains("<loc>https://derekbreden.com/transcripts/s/codex/s1</loc>"));
        assert!(xml.contains(
            "<loc>https://derekbreden.com/transcripts/s/markdown/may24chats/What%20is%20a%20bluff%3F</loc>"
        ));
        assert!(xml.contains("<loc>https://derekbreden.com/transcripts/s/claude/abc-123/agent-ff00</loc>"));
    }

    #[tokio::test]
    async fn paginates_long_sessions_with_self_referencing_canonicals() {
        let dir = tempfile::tempdir().unwrap();
        let db = dir.path().join("long.sqlite3");
        make_fixture_db(&db);
        {
            let conn = Connection::open(&db).unwrap();
            let total = (web::SESSION_PAGE_TURNS + 5) as i64;
            conn.execute(
                "INSERT INTO sessions VALUES (
                    'codex:long', 'codex', 'homesodamachine', 0, NULL, 'Long build', 'gpt-6.3',
                    '2026-10-03T06:00:00Z', '2026-10-03T09:00:00Z', '2026-10', ?1, 1, 100, 200, 0
                )",
                [total],
            )
            .unwrap();
            for seq in 1..=total {
                conn.execute(
                    "INSERT INTO turns VALUES (
                        ?1, 'codex:long', ?2, 'assistant', 'assistant', 0, '2026-10-03T06:00:00Z', 1,
                        '2026-10', 'homesodamachine', 'codex', 0, '', ?3
                    )",
                    rusqlite::params![1000 + seq, 3 * seq, format!("Turn body number {seq}")],
                )
                .unwrap();
            }
            conn.execute("INSERT INTO turns_fts(turns_fts) VALUES('rebuild')", []).unwrap();
        }
        let svc = Transcripts::from_file(db).unwrap();
        let router = svc.router();

        let p1 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/long")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(p1.status(), StatusCode::OK);
        let p1_html = String::from_utf8(
            p1.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(p1_html.contains("<link rel=\"canonical\" href=\"https://derekbreden.com/transcripts/s/codex/long\">"));
        assert!(p1_html.contains("<link rel=\"next\" href=\"https://derekbreden.com/transcripts/s/codex/long?page=2\">"));
        assert!(p1_html.contains("Turn body number 1"));
        assert!(!p1_html.contains("Turn body number 405"));

        let p2 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/long?page=2")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(p2.status(), StatusCode::OK);
        let p2_html = String::from_utf8(
            p2.into_body().collect().await.unwrap().to_bytes().to_vec(),
        )
        .unwrap();
        assert!(p2_html.contains("<link rel=\"canonical\" href=\"https://derekbreden.com/transcripts/s/codex/long?page=2\">"));
        assert!(p2_html.contains("<link rel=\"prev\" href=\"https://derekbreden.com/transcripts/s/codex/long\">"));
        assert!(p2_html.contains("Turn body number 405"));
        let (st, hits) = json_get(&router, "/transcripts/api/search?q=body&limit=6").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(hits["items"][0]["permalink"], "/transcripts/s/codex/long?page=2#turn-1215");
        assert_eq!(hits["items"][5]["permalink"], "/transcripts/s/codex/long#turn-1200");
        assert!(p2_html.contains("id=\"turn-1215\""));

        let p3 = router
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/transcripts/s/codex/long?page=3")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(p3.status(), StatusCode::NOT_FOUND);
    }

    #[test]
    fn handles_path_matches_only_dynamic_transcript_routes() {
        assert!(handles_path("/transcripts/api/stats"));
        assert!(handles_path("/transcripts/s/codex/abc"));
        assert!(handles_path("/transcripts/archive"));
        assert!(handles_path("/transcripts/archive/"));
        assert!(handles_path("/transcripts/repo/bomcad/"));
        assert!(handles_path("/transcripts/sitemap.xml"));
        assert!(!handles_path("/transcripts/"));
        assert!(!handles_path("/transcripts/app.js"));
        assert!(!handles_path("/transcripts/style.css"));
        assert!(!handles_path("/transcripts/stats.json"));
    }

    #[tokio::test]
    async fn syncs_compressed_db_from_object_store() {
        let dir = tempfile::tempdir().unwrap();
        let raw_db = dir.path().join("src.sqlite3");
        make_fixture_db(&raw_db);
        let raw_bytes = std::fs::read(&raw_db).unwrap();
        let compressed = zstd::stream::encode_all(raw_bytes.as_slice(), 3).unwrap();
        let sha = hex::encode(Sha256::digest(&compressed));
        let manifest = serde_json::json!({
            "schema_version": "1",
            "sha256": sha,
            "object": "transcripts/latest.db.zst"
        });

        let store: Arc<dyn ObjectStore> = Arc::new(InMemory::new());
        store
            .put(
                &object_store::path::Path::from("transcripts/latest.db.zst"),
                compressed.into(),
            )
            .await
            .unwrap();
        store
            .put(
                &object_store::path::Path::from("transcripts/manifest.json"),
                serde_json::to_vec(&manifest).unwrap().into(),
            )
            .await
            .unwrap();

        let cache_dir = dir.path().join("cache");
        let live = Arc::new(RwLock::new(None));
        let updated = sync::sync_once(&store, "transcripts", &cache_dir, &live)
            .await
            .unwrap();
        assert!(updated);
        assert!(live.read().unwrap().is_some());

        // Second sync with same manifest is a no-op.
        let again = sync::sync_once(&store, "transcripts", &cache_dir, &live)
            .await
            .unwrap();
        assert!(!again);
    }
}
