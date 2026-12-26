//! The dated zip of a site: everything it serves, in one file a person or an agent can keep.
//!
//! `zip/build.py` makes the file and uploads it to object storage beside a manifest. Each
//! machine keeps the newest copy on its own disk and answers for it at one address that never
//! changes. The date is in the name a browser saves it under. The same address with `.json`
//! on the end gives the date, the size and the SHA-256, which the front page's button shows.

#![forbid(unsafe_code)]

use std::fs;
use std::io;
use std::path::{Path, PathBuf};
use std::sync::{Arc, RwLock};
use std::time::{Duration, SystemTime, UNIX_EPOCH};

use bytes::Bytes;
use door_sites::{Body, StaticOptions, StaticSite};
use futures_util::StreamExt;
use http::header::{self, HeaderValue};
use http::{Method, Request, Response, StatusCode};
use http_body_util::{BodyExt, Full};
use object_store::path::Path as StorePath;
use object_store::{ObjectStore, ObjectStoreExt};
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use tokio::io::AsyncWriteExt;
use tokio::sync::watch;

/// Upper bounds on what is taken from object storage, whose bytes are treated as untrusted.
const MAX_MANIFEST_BYTES: usize = 64 * 1024;
const MAX_ZIP_BYTES: u64 = 1 << 30;
const PARTIAL: &str = ".partial";

#[derive(Debug, thiserror::Error)]
pub enum ZipError {
    #[error("object store: {0}")]
    Store(#[from] object_store::Error),
    #[error("io: {0}")]
    Io(#[from] io::Error),
    #[error("site: {0}")]
    Site(#[from] door_sites::SitesError),
    #[error("invalid manifest: {0}")]
    Manifest(String),
    #[error("background task: {0}")]
    Task(String),
}

#[derive(Debug, Clone)]
pub struct ZipOptions {
    /// Where this machine keeps its copy.
    pub dir: PathBuf,
    /// Key prefix inside the object store holding `manifest.json` and the zip.
    pub prefix: String,
    /// The address the zip is answered at, such as `/derekbreden.zip`.
    pub path: String,
    pub poll: Duration,
}

/// What `zip/build.py` says about the file beside it.
#[derive(Debug, Clone, Deserialize, Serialize)]
struct Manifest {
    #[serde(skip_serializing)]
    schema_version: String,
    /// The day the file was made, on Derek's clock: `2026-12-26`.
    as_of: String,
    built_at: String,
    /// The name it is saved under: `derekbreden-as-of-2026-12-26.zip`.
    name: String,
    bytes: u64,
    sha256: String,
    conversations: u64,
    #[serde(skip_serializing)]
    object: String,
}

struct Live {
    sha256: String,
    site: StaticSite,
    about: Bytes,
}

/// The newest zip of one site.
pub struct Zip {
    dir: PathBuf,
    prefix: String,
    path: String,
    live: RwLock<Option<Arc<Live>>>,
    shutdown: watch::Sender<bool>,
}

/// Whether `path` is an address a zip can be answered at: one plain name ending in `.zip`.
pub fn valid_path(path: &str) -> bool {
    path.strip_prefix('/').is_some_and(valid_name)
}

fn valid_name(name: &str) -> bool {
    name.len() <= 120
        && name.strip_suffix(".zip").is_some_and(|stem| {
            !stem.is_empty()
                && !stem.starts_with('.')
                && stem
                    .bytes()
                    .all(|b| b.is_ascii_alphanumeric() || matches!(b, b'-' | b'_' | b'.'))
        })
}

impl Zip {
    /// Opens the copy already on disk, if there is one, and starts looking in `store` for a
    /// newer one.
    pub async fn start(
        store: Arc<dyn ObjectStore>,
        options: ZipOptions,
    ) -> Result<Arc<Zip>, ZipError> {
        let poll = options.poll.max(Duration::from_secs(10));
        let (zip, mut stopping) = Zip::open(options).await?;
        tokio::spawn({
            let zip = zip.clone();
            async move {
                loop {
                    if let Err(error) = zip.sync(&store).await {
                        tracing::warn!(%error, "could not bring the zip up to date");
                    }
                    tokio::select! {
                        _ = stopping.changed() => break,
                        _ = tokio::time::sleep(poll) => {}
                    }
                }
            }
        });
        Ok(zip)
    }

    async fn open(options: ZipOptions) -> Result<(Arc<Zip>, watch::Receiver<bool>), ZipError> {
        if !valid_path(&options.path) {
            return Err(ZipError::Manifest(format!(
                "invalid address {:?}",
                options.path
            )));
        }
        tokio::fs::create_dir_all(&options.dir).await?;
        let (shutdown, stopping) = watch::channel(false);
        let zip = Arc::new(Zip {
            dir: options.dir,
            prefix: options.prefix.trim_matches('/').to_string(),
            path: options.path,
            live: RwLock::new(None),
            shutdown,
        });
        let found = tokio::task::spawn_blocking({
            let zip = zip.clone();
            move || zip.newest_on_disk()
        })
        .await
        .map_err(|e| ZipError::Task(e.to_string()))?;
        if let Some(live) = found {
            tracing::info!(sha = &live.sha256[..12], "serving the zip already on disk");
            zip.set(live);
        }
        Ok((zip, stopping))
    }

    /// Stops looking for newer ones.
    pub fn shutdown(&self) {
        let _ = self.shutdown.send(true);
    }

    /// Whether this answers for `path`: the zip's own address, or that address with `.json`.
    pub fn handles_path(&self, path: &str) -> bool {
        path == self.path || path.strip_suffix(".json") == Some(self.path.as_str())
    }

    /// Answers for the zip or for what is known about it.
    pub async fn respond<B>(&self, req: &Request<B>) -> Response<Body> {
        let live = self.live.read().unwrap_or_else(|e| e.into_inner()).clone();
        let Some(live) = live else {
            let mut resp = plain(
                StatusCode::SERVICE_UNAVAILABLE,
                "text/plain; charset=utf-8",
                Bytes::from_static(
                    b"This machine is still fetching the zip. Try again in a minute.\n",
                ),
                req.method(),
            );
            resp.headers_mut()
                .insert(header::RETRY_AFTER, HeaderValue::from_static("60"));
            return resp;
        };
        if req.uri().path() == self.path {
            return live.site.respond(req).await;
        }
        plain(
            StatusCode::OK,
            "application/json; charset=utf-8",
            live.about.clone(),
            req.method(),
        )
    }

    fn set(&self, live: Live) {
        *self.live.write().unwrap_or_else(|e| e.into_inner()) = Some(Arc::new(live));
    }

    fn file_name(&self) -> &str {
        self.path.trim_start_matches('/')
    }

    /// Opens `dir/<sha>/`, which holds the one zip, for serving.
    fn live(&self, manifest: &Manifest) -> Result<Live, ZipError> {
        let site = StaticSite::open(
            self.dir.join(&manifest.sha256),
            StaticOptions {
                extra_headers: vec![(
                    header::CONTENT_DISPOSITION.to_string(),
                    format!("attachment; filename=\"{}\"", manifest.name),
                )],
                ..StaticOptions::default()
            },
        )?;
        let about = serde_json::to_vec(manifest).map_err(|e| ZipError::Manifest(e.to_string()))?;
        Ok(Live {
            sha256: manifest.sha256.clone(),
            site,
            about: about.into(),
        })
    }

    /// The newest whole copy an earlier run left on this disk.
    fn newest_on_disk(&self) -> Option<Live> {
        let mut found: Vec<(SystemTime, Manifest)> = Vec::new();
        for entry in fs::read_dir(&self.dir).ok()?.flatten() {
            let path = entry.path();
            if path.extension().is_none_or(|ext| ext != "json") {
                continue;
            }
            let Some(manifest) = fs::read(&path).ok().and_then(|raw| check(&raw).ok()) else {
                continue;
            };
            let file = self.dir.join(&manifest.sha256).join(self.file_name());
            if fs::metadata(&file).is_ok_and(|m| m.len() == manifest.bytes) {
                let when = entry
                    .metadata()
                    .and_then(|m| m.modified())
                    .unwrap_or(UNIX_EPOCH);
                found.push((when, manifest));
            }
        }
        found.sort_by_key(|(when, _)| std::cmp::Reverse(*when));
        found
            .iter()
            .find_map(|(_, manifest)| match self.live(manifest) {
                Ok(live) => Some(live),
                Err(error) => {
                    tracing::warn!(%error, "ignoring a zip on disk");
                    None
                }
            })
    }

    /// Fetches the zip the manifest names, unless it is the one being served. Whatever goes
    /// wrong, the one being served stays.
    async fn sync(self: &Arc<Self>, store: &Arc<dyn ObjectStore>) -> Result<bool, ZipError> {
        let key = StorePath::parse(format!("{}/manifest.json", self.prefix))
            .map_err(|e| ZipError::Manifest(e.to_string()))?;
        let raw = match store.get(&key).await {
            Ok(found) => found.bytes().await?,
            Err(object_store::Error::NotFound { .. }) => return Ok(false),
            Err(error) => return Err(error.into()),
        };
        let manifest = check(&raw)?;
        let serving = |zip: &Zip| {
            zip.live
                .read()
                .unwrap_or_else(|e| e.into_inner())
                .as_ref()
                .is_some_and(|live| live.sha256 == manifest.sha256)
        };
        if serving(self) {
            return Ok(false);
        }
        if !manifest.object.starts_with(&format!("{}/", self.prefix)) {
            return Err(ZipError::Manifest(format!(
                "object {:?} is outside {:?}",
                manifest.object, self.prefix
            )));
        }
        let object =
            StorePath::parse(&manifest.object).map_err(|e| ZipError::Manifest(e.to_string()))?;

        let partial = self.dir.join(PARTIAL);
        if let Err(error) = download(store, &object, &partial, &manifest).await {
            let _ = tokio::fs::remove_file(&partial).await;
            return Err(error);
        }
        let live = tokio::task::spawn_blocking({
            let zip = self.clone();
            let manifest = manifest.clone();
            move || -> Result<Live, ZipError> {
                let dir = zip.dir.join(&manifest.sha256);
                fs::create_dir_all(&dir)?;
                fs::rename(&partial, dir.join(zip.file_name()))?;
                // Written last, so a manifest on disk always has its whole file beside it.
                fs::write(zip.dir.join(format!("{}.json", manifest.sha256)), &raw)?;
                zip.live(&manifest)
            }
        })
        .await
        .map_err(|e| ZipError::Task(e.to_string()))??;
        tracing::info!(
            sha = &manifest.sha256[..12],
            name = manifest.name,
            "serving a newer zip"
        );
        self.set(live);
        let zip = self.clone();
        let keep = manifest.sha256.clone();
        let _ = tokio::task::spawn_blocking(move || zip.prune(&keep)).await;
        Ok(true)
    }

    /// Leaves nothing in the directory but the copy being served. A download already under
    /// way keeps the file it opened.
    fn prune(&self, keep: &str) {
        let Ok(entries) = fs::read_dir(&self.dir) else {
            return;
        };
        for entry in entries.flatten() {
            if entry.file_name().to_string_lossy().starts_with(keep) {
                continue;
            }
            let path = entry.path();
            let _ = if path.is_dir() {
                fs::remove_dir_all(&path)
            } else {
                fs::remove_file(&path)
            };
        }
    }
}

/// Writes `object` to `to`, and refuses it unless it is exactly what the manifest says.
async fn download(
    store: &Arc<dyn ObjectStore>,
    object: &StorePath,
    to: &Path,
    manifest: &Manifest,
) -> Result<(), ZipError> {
    let mut stream = store.get(object).await?.into_stream();
    let mut file = tokio::fs::File::create(to).await?;
    let mut hash = Sha256::new();
    let mut len = 0u64;
    while let Some(chunk) = stream.next().await {
        let chunk = chunk?;
        len = len.saturating_add(chunk.len() as u64);
        if len > manifest.bytes {
            return Err(ZipError::Manifest("the zip is longer than it says".into()));
        }
        hash.update(&chunk);
        file.write_all(&chunk).await?;
    }
    file.flush().await?;
    file.sync_all().await?;
    let sha256 = hex::encode(hash.finalize());
    if len != manifest.bytes || sha256 != manifest.sha256 {
        return Err(ZipError::Manifest(format!(
            "expected {} bytes with SHA-256 {}, got {len} with {sha256}",
            manifest.bytes, manifest.sha256
        )));
    }
    Ok(())
}

fn check(raw: &[u8]) -> Result<Manifest, ZipError> {
    if raw.len() > MAX_MANIFEST_BYTES {
        return Err(ZipError::Manifest("too large".into()));
    }
    let manifest: Manifest =
        serde_json::from_slice(raw).map_err(|e| ZipError::Manifest(e.to_string()))?;
    let sound = manifest.schema_version == "1"
        && valid_name(&manifest.name)
        && (1..=MAX_ZIP_BYTES).contains(&manifest.bytes)
        && manifest.sha256.len() == 64
        && manifest
            .sha256
            .bytes()
            .all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f'));
    if sound {
        Ok(manifest)
    } else {
        Err(ZipError::Manifest("a field is out of bounds".into()))
    }
}

fn plain(
    status: StatusCode,
    content_type: &'static str,
    body: Bytes,
    method: &Method,
) -> Response<Body> {
    let len = body.len();
    let body = if method == Method::HEAD {
        Bytes::new()
    } else {
        body
    };
    let mut resp = Response::new(
        Full::new(body)
            .map_err(|never| match never {})
            .boxed_unsync(),
    );
    *resp.status_mut() = status;
    let headers = resp.headers_mut();
    headers.insert(header::CONTENT_TYPE, HeaderValue::from_static(content_type));
    headers.insert(header::CONTENT_LENGTH, HeaderValue::from(len));
    headers.insert(header::CACHE_CONTROL, HeaderValue::from_static("no-cache"));
    resp
}

#[cfg(test)]
mod tests {
    use super::*;
    use object_store::memory::InMemory;

    async fn publish(store: &Arc<dyn ObjectStore>, day: &str, body: &[u8], sha256: Option<&str>) {
        let manifest = serde_json::json!({
            "schema_version": "1",
            "as_of": day,
            "built_at": format!("{day}T18:00:00Z"),
            "name": format!("derekbreden-as-of-{day}.zip"),
            "bytes": body.len(),
            "sha256": sha256.map_or_else(|| hex::encode(Sha256::digest(body)), str::to_string),
            "conversations": 3,
            "object": "zip/latest.zip",
        });
        for (key, bytes) in [
            ("zip/latest.zip", body.to_vec()),
            ("zip/manifest.json", manifest.to_string().into_bytes()),
        ] {
            store
                .put(&StorePath::from(key), bytes.into())
                .await
                .unwrap();
        }
    }

    fn options(dir: &Path) -> ZipOptions {
        ZipOptions {
            dir: dir.to_path_buf(),
            prefix: "zip".into(),
            path: "/derekbreden.zip".into(),
            poll: Duration::from_secs(3600),
        }
    }

    async fn get(zip: &Zip, path: &str, range: Option<&str>) -> (Response<()>, Bytes) {
        let mut req = Request::builder().uri(path);
        if let Some(range) = range {
            req = req.header("range", range);
        }
        let (parts, body) = zip.respond(&req.body(()).unwrap()).await.into_parts();
        let bytes = body.collect().await.unwrap().to_bytes();
        (Response::from_parts(parts, ()), bytes)
    }

    #[tokio::test]
    async fn serves_the_newest_zip_at_one_address() {
        let dir = tempfile::tempdir().unwrap();
        let store: Arc<dyn ObjectStore> = Arc::new(InMemory::new());
        let (zip, _stopping) = Zip::open(options(dir.path())).await.unwrap();
        assert!(zip.handles_path("/derekbreden.zip") && zip.handles_path("/derekbreden.zip.json"));
        assert!(!zip.handles_path("/derekbreden.json") && !zip.handles_path("/"));

        // Nothing has been published yet.
        assert!(!zip.sync(&store).await.unwrap());
        let (resp, _) = get(&zip, "/derekbreden.zip", None).await;
        assert_eq!(resp.status(), StatusCode::SERVICE_UNAVAILABLE);

        publish(&store, "2026-12-26", b"the first zip", None).await;
        assert!(zip.sync(&store).await.unwrap());
        assert!(!zip.sync(&store).await.unwrap());
        let (resp, body) = get(&zip, "/derekbreden.zip", None).await;
        assert_eq!(resp.status(), StatusCode::OK);
        assert_eq!(&body[..], b"the first zip");
        assert_eq!(resp.headers()["content-type"], "application/zip");
        assert_eq!(
            resp.headers()["content-disposition"],
            "attachment; filename=\"derekbreden-as-of-2026-12-26.zip\""
        );

        // A download that broke off can pick up where it stopped.
        let (resp, body) = get(&zip, "/derekbreden.zip", Some("bytes=4-8")).await;
        assert_eq!(resp.status(), StatusCode::PARTIAL_CONTENT);
        assert_eq!(&body[..], b"first");

        let (resp, body) = get(&zip, "/derekbreden.zip.json", None).await;
        assert_eq!(
            resp.headers()["content-type"],
            "application/json; charset=utf-8"
        );
        let about: serde_json::Value = serde_json::from_slice(&body).unwrap();
        assert_eq!(about["as_of"], "2026-12-26");
        assert_eq!(about["bytes"], 13);
        assert!(about.get("object").is_none());

        // The next one replaces it, and only one copy is kept.
        publish(&store, "2026-12-27", b"the second zip", None).await;
        assert!(zip.sync(&store).await.unwrap());
        let (_, body) = get(&zip, "/derekbreden.zip", None).await;
        assert_eq!(&body[..], b"the second zip");
        let kept = fs::read_dir(dir.path())
            .unwrap()
            .flatten()
            .filter(|e| e.path().extension().is_some_and(|ext| ext == "json"))
            .count();
        assert_eq!(kept, 1);

        // A machine that restarts answers from its own disk.
        let (again, _stopping) = Zip::open(options(dir.path())).await.unwrap();
        let (_, body) = get(&again, "/derekbreden.zip", None).await;
        assert_eq!(&body[..], b"the second zip");
    }

    #[tokio::test]
    async fn keeps_the_last_good_zip_when_a_new_one_is_wrong() {
        let dir = tempfile::tempdir().unwrap();
        let store: Arc<dyn ObjectStore> = Arc::new(InMemory::new());
        let (zip, _stopping) = Zip::open(options(dir.path())).await.unwrap();
        publish(&store, "2026-12-26", b"good", None).await;
        zip.sync(&store).await.unwrap();

        publish(
            &store,
            "2026-12-27",
            b"not what it says",
            Some(&"0".repeat(64)),
        )
        .await;
        assert!(zip.sync(&store).await.is_err());
        let (_, body) = get(&zip, "/derekbreden.zip", None).await;
        assert_eq!(&body[..], b"good");
        assert!(!dir.path().join(PARTIAL).exists());
    }

    #[test]
    fn refuses_names_that_could_change_a_header_or_a_path() {
        for bad in [
            "/a/b.zip",
            "/.zip",
            "/..zip.zip/",
            "a.zip",
            "/a.tar",
            "/a\"b.zip",
            "/../a.zip",
        ] {
            assert!(!valid_path(bad), "{bad}");
        }
        assert!(valid_path("/derekbreden.zip"));
        assert!(check(br#"{"schema_version":"1","as_of":"x","built_at":"x","name":"a\"\r\nb.zip","bytes":1,"sha256":"","conversations":0,"object":"zip/a"}"#).is_err());
    }
}
