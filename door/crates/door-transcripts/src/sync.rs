//! Syncing the compressed read-only SQLite archive from object storage (R2).

use std::fs;
use std::io::{self, Read, Write};
use std::path::{Path, PathBuf};
use std::sync::{Arc, OnceLock, RwLock};
use std::time::Duration;

use bytes::Bytes;
use http::HeaderValue;

use object_store::path::Path as StorePath;
use object_store::{ObjectStore, ObjectStoreExt};
use serde::Deserialize;
use sha2::{Digest, Sha256};
use tokio::sync::watch;

use crate::TranscriptsError;
use crate::query::validate_and_read_meta;

/// Upper bounds when streaming from object storage, treating bytes as untrusted.
const MAX_MANIFEST_BYTES: usize = 256 * 1024;
const MAX_COMPRESSED_BYTES: u64 = 512 << 20;
const MAX_DB_BYTES: u64 = 2 << 30;
const DB_PREFIX: &str = "db-";
const DB_SUFFIX: &str = ".sqlite3";

#[derive(Debug, Clone)]
pub(crate) struct CachedXml {
    pub etag: HeaderValue,
    pub plain: Bytes,
    pub gzip: Option<Bytes>,
}

#[derive(Debug, Clone)]
pub(crate) struct LiveDb {
    pub sha256: String,
    pub path: PathBuf,
    pub built_at: String,
    pub stats_json: String,
    pub recordings: crate::audio::Recordings,
    pub sitemap: Arc<OnceLock<CachedXml>>,
}

#[derive(Debug, Deserialize)]
struct Manifest {
    schema_version: String,
    sha256: String,
    object: String,
}

fn is_valid_sha256(s: &str) -> bool {
    s.len() == 64 && s.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b))
}

fn safe_object_path(prefix: &str, object: &str) -> Option<StorePath> {
    let prefix = prefix.trim_matches('/');
    let expected_start = if prefix.is_empty() {
        String::new()
    } else {
        format!("{prefix}/")
    };
    if !object.starts_with(&expected_start) || object.contains("..") {
        return None;
    }
    StorePath::parse(object).ok()
}

/// Loads the newest valid `db-*.sqlite3` already present in `dir` so restarts answer immediately.
pub(crate) fn load_existing(dir: &Path) -> Option<LiveDb> {
    let entries = fs::read_dir(dir).ok()?;
    let mut candidates: Vec<(std::time::SystemTime, String, PathBuf)> = Vec::new();
    for entry in entries.flatten() {
        let path = entry.path();
        let Some(name) = path.file_name().and_then(|n| n.to_str()) else {
            continue;
        };
        let Some(rest) = name.strip_prefix(DB_PREFIX).and_then(|s| s.strip_suffix(DB_SUFFIX)) else {
            continue;
        };
        if !is_valid_sha256(rest) {
            continue;
        }
        let mtime = entry
            .metadata()
            .and_then(|m| m.modified())
            .unwrap_or(std::time::SystemTime::UNIX_EPOCH);
        candidates.push((mtime, rest.to_string(), path));
    }
    candidates.sort_by_key(|a| std::cmp::Reverse(a.0));
    for (_mtime, sha, path) in candidates {
        match validate_and_read_meta(&path) {
            Ok(meta) => {
                return Some(LiveDb {
                    sha256: sha,
                    path,
                    built_at: meta.built_at,
                    stats_json: meta.stats_json,
                    recordings: meta.recordings,
                    sitemap: Arc::new(OnceLock::new()),
                });
            }
            Err(error) => {
                tracing::warn!(path = %path.display(), %error, "ignoring invalid cached transcript db");
            }
        }
    }
    None
}

/// Removes stale `db-*.sqlite3` and `.partial-*` files, keeping only `keep_sha`.
fn prune_old(dir: &Path, keep_sha: &str) {
    let keep_name = format!("{DB_PREFIX}{keep_sha}{DB_SUFFIX}");
    let Ok(entries) = fs::read_dir(dir) else {
        return;
    };
    for entry in entries.flatten() {
        let path = entry.path();
        let Some(name) = path.file_name().and_then(|n| n.to_str()) else {
            continue;
        };
        let is_old_db = name.starts_with(DB_PREFIX) && name.ends_with(DB_SUFFIX) && name != keep_name;
        let is_tmp = name.starts_with(".partial-");
        if is_old_db || is_tmp {
            let _ = fs::remove_file(&path);
        }
    }
}

/// Checks `{prefix}/manifest.json` in `store` and installs a new archive if its SHA-256 differs.
pub(crate) async fn sync_once(
    store: &Arc<dyn ObjectStore>,
    prefix: &str,
    dir: &Path,
    live: &Arc<RwLock<Option<LiveDb>>>,
) -> Result<bool, TranscriptsError> {
    let manifest_key = StorePath::parse(format!("{}/manifest.json", prefix.trim_matches('/')))
        .map_err(|e| TranscriptsError::InvalidManifest(e.to_string()))?;

    let manifest_bytes = match store.get(&manifest_key).await {
        Ok(res) => res.bytes().await?,
        Err(object_store::Error::NotFound { .. }) => {
            tracing::debug!(key = %manifest_key, "no transcripts manifest in store yet");
            return Ok(false);
        }
        Err(err) => return Err(TranscriptsError::Store(err)),
    };
    if manifest_bytes.len() > MAX_MANIFEST_BYTES {
        return Err(TranscriptsError::InvalidManifest("manifest too large".into()));
    }
    let manifest: Manifest = serde_json::from_slice(&manifest_bytes)
        .map_err(|e| TranscriptsError::InvalidManifest(e.to_string()))?;
    if manifest.schema_version != "1" {
        return Err(TranscriptsError::InvalidManifest(format!(
            "unsupported schema_version {:?}",
            manifest.schema_version
        )));
    }
    if !is_valid_sha256(&manifest.sha256) {
        return Err(TranscriptsError::InvalidManifest("invalid sha256".into()));
    }

    let already_live = live
        .read()
        .unwrap_or_else(|e| e.into_inner())
        .as_ref()
        .is_some_and(|cur| cur.sha256 == manifest.sha256);
    if already_live {
        return Ok(false);
    }

    let obj_path = safe_object_path(prefix, &manifest.object).ok_or_else(|| {
        TranscriptsError::InvalidManifest(format!("invalid object path {:?}", manifest.object))
    })?;

    tracing::info!(sha = &manifest.sha256[..12], object = %obj_path, "downloading transcripts archive");
    let compressed = store.get(&obj_path).await?.bytes().await?;
    if compressed.len() as u64 > MAX_COMPRESSED_BYTES {
        return Err(TranscriptsError::InvalidManifest(
            "compressed archive exceeds limit".into(),
        ));
    }

    let actual_sha = hex::encode(Sha256::digest(&compressed));
    if actual_sha != manifest.sha256 {
        return Err(TranscriptsError::InvalidManifest(format!(
            "sha256 mismatch: expected {}, got {actual_sha}",
            manifest.sha256
        )));
    }

    let dir_owned = dir.to_path_buf();
    let sha_owned = manifest.sha256.clone();
    let installed = tokio::task::spawn_blocking(move || -> Result<LiveDb, TranscriptsError> {
        fs::create_dir_all(&dir_owned)?;
        let tmp_path = dir_owned.join(format!(".partial-{}.sqlite3", &sha_owned[..12]));
        let final_path = dir_owned.join(format!("{DB_PREFIX}{sha_owned}{DB_SUFFIX}"));

        let decompress_res = (|| -> Result<(), TranscriptsError> {
            let mut decoder = zstd::stream::read::Decoder::new(compressed.as_ref())?;
            let mut out = fs::File::create(&tmp_path)?;
            let mut limited = (&mut decoder).take(MAX_DB_BYTES + 1);
            let written = io::copy(&mut limited, &mut out)?;
            if written > MAX_DB_BYTES {
                return Err(TranscriptsError::InvalidDb(
                    "decompressed database exceeds size limit".into(),
                ));
            }
            out.flush()?;
            Ok(())
        })();

        if let Err(err) = decompress_res {
            let _ = fs::remove_file(&tmp_path);
            return Err(err);
        }

        let meta = match validate_and_read_meta(&tmp_path) {
            Ok(meta) => meta,
            Err(err) => {
                let _ = fs::remove_file(&tmp_path);
                return Err(err);
            }
        };

        fs::rename(&tmp_path, &final_path)?;
        Ok(LiveDb {
            sha256: sha_owned,
            path: final_path,
            built_at: meta.built_at,
            stats_json: meta.stats_json,
            recordings: meta.recordings,
            sitemap: Arc::new(OnceLock::new()),
        })
    })
    .await
    .map_err(|e| TranscriptsError::Task(e.to_string()))??;

    let keep_sha = installed.sha256.clone();
    {
        let mut guard = live.write().unwrap_or_else(|e| e.into_inner());
        *guard = Some(installed);
    }
    tracing::info!(sha = &keep_sha[..12], "activated updated transcripts archive");
    let dir_prune = dir.to_path_buf();
    let _ = tokio::task::spawn_blocking(move || prune_old(&dir_prune, &keep_sha)).await;
    Ok(true)
}

pub(crate) fn spawn_poller(
    store: Arc<dyn ObjectStore>,
    prefix: String,
    dir: PathBuf,
    live: Arc<RwLock<Option<LiveDb>>>,
    poll: Duration,
    mut shutdown: watch::Receiver<bool>,
) {
    tokio::spawn(async move {
        loop {
            if let Err(error) = sync_once(&store, &prefix, &dir, &live).await {
                tracing::warn!(%error, "transcripts archive sync failed");
            }
            tokio::select! {
                _ = shutdown.changed() => break,
                _ = tokio::time::sleep(poll) => {}
            }
        }
    });
}
