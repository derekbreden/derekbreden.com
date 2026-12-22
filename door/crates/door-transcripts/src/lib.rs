//! Live read-only search and stats API over Derek's scrubbed public-repo AI transcripts.
//!
//! Each `door` machine mirrors `transcripts/latest.db.zst` (verified against
//! `transcripts/manifest.json`) from object storage into its local data directory and serves
//! `/transcripts/api/stats`, `/transcripts/api/search`, and `/transcripts/api/session`.

#![forbid(unsafe_code)]

mod query;
mod sync;

use std::path::PathBuf;
use std::sync::{Arc, RwLock};
use std::time::Duration;

use axum::extract::{Query, State};
use axum::http::header::{CACHE_CONTROL, CONTENT_TYPE, RETRY_AFTER};
use axum::http::{HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use axum::routing::get;
use axum::{Json, Router};
use object_store::ObjectStore;
use serde::Deserialize;
use tokio::sync::watch;

use crate::query::{SearchParams, default_session_limit, fetch_session, run_search, validate_and_read_meta};
use crate::sync::{LiveDb, load_existing, spawn_poller};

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
}

impl TranscriptsOptions {
    pub fn new(dir: impl Into<PathBuf>, prefix: impl Into<String>) -> Self {
        Self {
            dir: dir.into(),
            prefix: prefix.into(),
            poll: Duration::from_secs(300),
        }
    }
}

pub struct Transcripts {
    live: Arc<RwLock<Option<LiveDb>>>,
    shutdown: watch::Sender<bool>,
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
            shutdown: shutdown_tx,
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
        })));
        let (shutdown_tx, _) = watch::channel(false);
        Ok(Arc::new(Self {
            live,
            shutdown: shutdown_tx,
        }))
    }

    /// Stops the background poller.
    pub fn shutdown(&self) {
        let _ = self.shutdown.send(true);
    }

    /// Axum router answering `/transcripts/api/stats`, `/transcripts/api/search`, and `/transcripts/api/session`.
    pub fn router(self: &Arc<Self>) -> Router {
        Router::new()
            .route("/transcripts/api/stats", get(handle_stats))
            .route("/transcripts/api/search", get(handle_search))
            .route("/transcripts/api/session", get(handle_session))
            .with_state(self.clone())
    }

    fn current(&self) -> Option<LiveDb> {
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

async fn handle_stats(State(state): State<Arc<Transcripts>>) -> Response {
    let Some(db) = state.current() else {
        return unavailable();
    };
    let mut resp = (StatusCode::OK, db.stats_json).into_response();
    resp.headers_mut().insert(
        CONTENT_TYPE,
        HeaderValue::from_static("application/json; charset=utf-8"),
    );
    resp.headers_mut()
        .insert(CACHE_CONTROL, HeaderValue::from_static("public, max-age=120"));
    resp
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
        return unavailable();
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
            resp
        }
        Ok(Err(error)) => {
            tracing::warn!(%error, "transcript search failed");
            server_error("search query failed")
        }
        Err(error) => {
            tracing::warn!(%error, "transcript search task failed");
            server_error("search task failed")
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
        return unavailable();
    };
    let Some(id) = raw.id.as_deref().map(str::trim).filter(|s| !s.is_empty() && s.len() <= 200) else {
        return (
            StatusCode::BAD_REQUEST,
            Json(serde_json::json!({ "error": "missing session id" })),
        )
            .into_response();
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
            resp
        }
        Ok(Ok(None)) => (
            StatusCode::NOT_FOUND,
            Json(serde_json::json!({ "error": "session not found" })),
        )
            .into_response(),
        Ok(Err(error)) => {
            tracing::warn!(%error, "session read failed");
            server_error("session lookup failed")
        }
        Err(error) => {
            tracing::warn!(%error, "session read task failed");
            server_error("session task failed")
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

    fn make_fixture_db(path: &std::path::Path) {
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
        assert_eq!(browse["total"], 2);

        let (st, fts) = json_get(&router, "/transcripts/api/search?q=bend+radius").await;
        assert_eq!(st, StatusCode::OK);
        assert_eq!(fts["mode"], "turns");
        assert_eq!(fts["total"], 1);
        assert_eq!(fts["items"][0]["session_id"], "codex:s1");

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
