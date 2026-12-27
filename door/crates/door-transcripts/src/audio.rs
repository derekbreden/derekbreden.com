//! Only recordings selected by the live transcript archive are public. An object
//! left in storage after a redaction must stop playing with the next archive.

use std::collections::HashSet;
use std::ops::Range;
use std::sync::Arc;

use axum::body::{Body, to_bytes};
use axum::extract::State;
use axum::response::{IntoResponse, Response};
use bytes::Bytes;
use http::{HeaderMap, HeaderValue, Method, StatusCode, Uri, header};
use object_store::path::Path;
use object_store::{Attribute, ObjectStore, ObjectStoreExt};
use rusqlite::Connection;
use sha2::{Digest, Sha256};
use tokio::sync::Mutex;

use crate::Transcripts;

const ROUTE: &str = "/transcripts/audio/";
const MEDIA: &str = "audio/mp4";
const MAX_BYTES: usize = 12 * 1024 * 1024;

fn valid_filename(name: &str) -> bool {
    name.strip_suffix(".m4a")
        .is_some_and(|id| id.len() == 32 && id.bytes().all(|b| matches!(b, b'a'..=b'p')))
}

#[derive(Clone, Debug, Default)]
pub(crate) struct Recordings(Arc<HashSet<String>>);

impl Recordings {
    pub(crate) fn load(conn: &Connection) -> Self {
        // Older archives have no recordings table. A partial read must not
        // inherit permissions from the previous archive either.
        let names = (|| -> rusqlite::Result<HashSet<String>> {
            let mut stmt =
                conn.prepare("SELECT filename FROM recordings WHERE length(filename)=36")?;
            let rows = stmt.query_map([], |r| r.get::<_, String>(0))?;
            let mut names = HashSet::new();
            for name in rows {
                let name = name?;
                if valid_filename(&name) {
                    names.insert(name);
                }
            }
            Ok(names)
        })();
        Self(Arc::new(names.unwrap_or_default()))
    }

    pub(crate) fn player_path(&self, text: &str) -> Option<String> {
        let name = text
            .strip_prefix("https://derekbreden.com")?
            .strip_prefix(ROUTE)?;
        let trusted = self.0.get(name)?;
        Some(format!("{ROUTE}{trusted}"))
    }
}

// The publisher maps each hexadecimal digit to a-p so the privacy scrubber
// never mistakes a run of digits for a phone or account number.
fn filename(bytes: &[u8]) -> String {
    let mut name = String::with_capacity(36);
    for b in Sha256::digest(bytes).iter().take(16) {
        name.push(char::from(b'a' + (b >> 4)));
        name.push(char::from(b'a' + (b & 15)));
    }
    name.push_str(".m4a");
    name
}

pub(super) struct Source {
    store: Arc<dyn ObjectStore>,
    root: Path,
    // Safari first asks for two bytes and then requests more ranges. Verify
    // the full recording just once and retain at most one clip between reads.
    last: Mutex<Option<(String, Bytes)>>,
}

impl Source {
    pub(super) fn new(store: Arc<dyn ObjectStore>, prefix: &str) -> Option<Self> {
        let prefix = prefix.trim_matches('/');
        if prefix.is_empty() {
            return None;
        }
        Some(Self {
            store,
            root: Path::parse(prefix).ok()?.join("audio"),
            last: Mutex::new(None),
        })
    }

    async fn read(&self, name: &str) -> Option<Bytes> {
        let mut last = self.last.lock().await;
        if let Some((key, bytes)) = last.as_ref()
            && key == name
        {
            return Some(bytes.clone());
        }
        let result = self.store.get(&self.root.clone().join(name)).await.ok()?;
        let size = usize::try_from(result.meta.size).ok()?;
        if !(13..=MAX_BYTES).contains(&size)
            || result
                .attributes
                .get(&Attribute::ContentType)
                .is_some_and(|t| !t.eq_ignore_ascii_case(MEDIA))
        {
            return None;
        }
        // Enforce the cap on the stream even if metadata misstates the size.
        let data = to_bytes(Body::from_stream(result.into_stream()), MAX_BYTES)
            .await
            .ok()?;
        if data.len() != size || data.get(4..8) != Some(b"ftyp") || filename(&data) != name {
            return None;
        }
        *last = Some((name.to_owned(), data.clone()));
        Some(data)
    }
}

fn permitted(state: &Transcripts, name: &str) -> bool {
    state.live.read().is_ok_and(|live| {
        live.as_ref()
            .is_some_and(|db| db.recordings.0.contains(name))
    })
}

pub(super) async fn serve(
    State(state): State<Arc<Transcripts>>,
    method: Method,
    uri: Uri,
    headers: HeaderMap,
) -> Response {
    // Keep the raw path so encoded separators and alternate encodings never
    // become storage keys. Do not echo storage errors or object metadata.
    let Some(name) = uri
        .path()
        .strip_prefix(ROUTE)
        .filter(|name| valid_filename(name))
    else {
        return StatusCode::NOT_FOUND.into_response();
    };
    let Some(source) = state.audio.as_ref().filter(|_| permitted(&state, name)) else {
        return StatusCode::NOT_FOUND.into_response();
    };
    let Some(data) = source.read(name).await else {
        return StatusCode::NOT_FOUND.into_response();
    };
    // The active archive could have changed during the fetch.
    if !permitted(&state, name) {
        return StatusCode::NOT_FOUND.into_response();
    }
    let mut response = playback(&method, &headers, data);
    let h = response.headers_mut();
    h.insert(header::ACCEPT_RANGES, HeaderValue::from_static("bytes"));
    h.insert(header::CONTENT_TYPE, HeaderValue::from_static(MEDIA));
    h.insert(header::CACHE_CONTROL, HeaderValue::from_static("no-store"));
    h.insert(
        header::X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    response
}

fn playback(method: &Method, headers: &HeaderMap, data: Bytes) -> Response {
    let len = data.len();
    if method == Method::HEAD {
        return ([(header::CONTENT_LENGTH, HeaderValue::from(len))], ()).into_response();
    }
    if let Some(value) = headers.get(header::RANGE)
        && !headers.contains_key(header::IF_RANGE)
    {
        let range = value.to_str().ok().and_then(|s| byte_range(s, len));
        if let Some(range) = range
            && let Some(part) = data.get(range.clone())
        {
            let bounds = format!(
                "bytes {}-{}/{len}",
                range.start,
                range.end.saturating_sub(1)
            );
            return (
                StatusCode::PARTIAL_CONTENT,
                [
                    (header::CONTENT_RANGE, bounds),
                    (header::CONTENT_LENGTH, part.len().to_string()),
                ],
                data.slice_ref(part),
            )
                .into_response();
        }
        return (
            StatusCode::RANGE_NOT_SATISFIABLE,
            [(header::CONTENT_RANGE, format!("bytes */{len}"))],
        )
            .into_response();
    }
    ([(header::CONTENT_LENGTH, HeaderValue::from(len))], data).into_response()
}

fn byte_range(value: &str, len: usize) -> Option<Range<usize>> {
    let (unit, range) = value.trim().split_once('=')?;
    if !unit.eq_ignore_ascii_case("bytes") {
        return None;
    }
    let number = |s: &str| {
        if !s.bytes().all(|c| c.is_ascii_digit()) {
            return None;
        }
        s.parse::<usize>().ok()
    };
    let (start, end) = range.split_once('-')?;
    let range = if start.is_empty() {
        len.saturating_sub(number(end)?)..len
    } else {
        let stop = if end.is_empty() {
            len
        } else {
            number(end)?.saturating_add(1).min(len)
        };
        number(start)?..stop
    };
    (!range.is_empty()).then_some(range)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{TranscriptsOptions, handles_path, tests::make_fixture_db};
    use http::Request;
    use object_store::{Attributes, memory::InMemory};
    use tower::ServiceExt;

    const CLIP: &[u8] = b"\0\0\0\x18ftypM4A abcdefgh";
    const NAME: &str = "gbolpcgadhfnjjokpclpnakjaalkgjnp.m4a";

    async fn request(
        service: &Arc<Transcripts>,
        path: &str,
        verb: Method,
        range: Option<&str>,
    ) -> (StatusCode, HeaderMap, Bytes) {
        let mut request = Request::builder().method(verb).uri(path);
        if let Some(range) = range {
            request = request.header(header::RANGE, range);
        }
        let resp = service
            .router()
            .oneshot(request.body(Body::empty()).unwrap())
            .await
            .unwrap();
        let (parts, body) = resp.into_parts();
        (
            parts.status,
            parts.headers,
            to_bytes(body, MAX_BYTES).await.unwrap(),
        )
    }

    #[tokio::test]
    async fn plays_the_listed_clip_and_stops_even_cached_ranges_after_redaction() {
        let temp = tempfile::tempdir().unwrap();
        let db = temp.path().join(format!("db-{}.sqlite3", "1".repeat(64)));
        make_fixture_db(&db);
        let conn = Connection::open(&db).unwrap();
        let old = Recordings::load(&conn);
        conn.execute_batch("CREATE TABLE recordings(filename TEXT PRIMARY KEY);")
            .unwrap();
        conn.execute("INSERT INTO recordings VALUES (?1)", [NAME])
            .unwrap();
        let store = Arc::new(InMemory::new());
        let key = Path::from("published/audio").join(NAME);
        store.put(&key, CLIP.into()).await.unwrap();
        let svc = Transcripts::start(
            store.clone(),
            TranscriptsOptions::new(temp.path(), "published"),
        )
        .await
        .unwrap();
        let route = format!("{ROUTE}{NAME}");
        assert!(handles_path(&route));
        let (status, h, body) = request(&svc, &route, Method::HEAD, None).await;
        assert_eq!(status, StatusCode::OK);
        assert_eq!(h[header::CONTENT_LENGTH], "20");
        assert_eq!(h[header::ACCEPT_RANGES], "bytes");
        assert_eq!(h[header::CONTENT_TYPE], MEDIA);
        assert_eq!(h[header::X_CONTENT_TYPE_OPTIONS], "nosniff");
        assert_eq!(h[header::CACHE_CONTROL], "no-store");
        assert!(body.is_empty());
        let (status, _, body) = request(&svc, &route, Method::GET, None).await;
        assert_eq!(status, StatusCode::OK);
        assert_eq!(body, CLIP);
        for (range, expected, clip) in [
            ("bytes=0-1", "bytes 0-1/20", &CLIP[..2]),
            ("bytes=4-7", "bytes 4-7/20", b"ftyp"),
            ("bytes=17-", "bytes 17-19/20", b"fgh"),
            ("bytes=-4", "bytes 16-19/20", b"efgh"),
            ("bytes=18-999", "bytes 18-19/20", b"gh"),
        ] {
            let (status, h, body) = request(&svc, &route, Method::GET, Some(range)).await;
            assert_eq!(status, StatusCode::PARTIAL_CONTENT);
            assert_eq!(h[header::CONTENT_RANGE], expected);
            assert_eq!(h[header::CONTENT_LENGTH], clip.len().to_string());
            assert_eq!(body, clip);
        }
        for range in [
            "bytes=20-",
            "bytes=8-2",
            "bytes=-0",
            "bytes=1-2,7-8",
            "bytes=18446744073709551616-",
        ] {
            let (status, h, body) = request(&svc, &route, Method::GET, Some(range)).await;
            assert_eq!(status, StatusCode::RANGE_NOT_SATISFIABLE);
            assert_eq!(h[header::CONTENT_RANGE], "bytes */20");
            assert!(body.is_empty());
        }
        for bad in [
            "../manifest.json".to_owned(),
            NAME.replace('g', "%67"),
            format!("{NAME}/x"),
            format!("{NAME}%2F"),
            NAME.to_uppercase(),
        ] {
            let (status, _, _) = request(&svc, &format!("{ROUTE}{bad}"), Method::GET, None).await;
            assert_eq!(status, StatusCode::NOT_FOUND);
        }
        svc.live.write().unwrap().as_mut().unwrap().recordings = old;
        let (status, _, body) = request(&svc, &route, Method::GET, Some("bytes=0-1")).await;
        assert_eq!(status, StatusCode::NOT_FOUND);
        assert!(body.is_empty());
        svc.shutdown();
    }

    #[tokio::test]
    async fn only_the_configured_key_with_the_expected_audio_bytes_can_play() {
        let store = Arc::new(InMemory::new());
        let source = Source::new(store.clone(), "published").unwrap();
        let key = Path::from("published/audio").join(NAME);
        store
            .put(&Path::from("private/audio").join(NAME), CLIP.into())
            .await
            .unwrap();
        assert!(source.read(NAME).await.is_none());
        store
            .put(&key, b"\0\0\0\x18ftypM4A wrong".as_slice().into())
            .await
            .unwrap();
        assert!(source.read(NAME).await.is_none());
        store
            .put(&key, vec![0; MAX_BYTES + 1].into())
            .await
            .unwrap();
        assert!(source.read(NAME).await.is_none());
        let mut attrs = Attributes::new();
        attrs.insert(Attribute::ContentType, "text/html".into());
        store
            .put_opts(&key, CLIP.into(), attrs.clone().into())
            .await
            .unwrap();
        assert!(source.read(NAME).await.is_none());
        attrs.insert(Attribute::ContentType, MEDIA.into());
        store
            .put_opts(&key, CLIP.into(), attrs.into())
            .await
            .unwrap();
        assert_eq!(source.read(NAME).await.unwrap(), CLIP);
    }

    #[tokio::test]
    async fn only_the_exact_public_recording_turn_gets_a_player() {
        let temp = tempfile::tempdir().unwrap();
        let db = temp.path().join("live.sqlite3");
        make_fixture_db(&db);
        let conn = Connection::open(&db).unwrap();
        conn.execute_batch("
            CREATE TABLE recordings(filename TEXT PRIMARY KEY);
            UPDATE sessions SET id='all-ears:s1',runtime='all-ears' WHERE id='codex:s1';
            UPDATE turns SET session_id='all-ears:s1',runtime='all-ears' WHERE session_id='codex:s1';
        ").unwrap();
        conn.execute("INSERT INTO recordings VALUES (?1)", [NAME])
            .unwrap();
        let route = format!("{ROUTE}{NAME}");
        let text = format!("https://derekbreden.com{route}");
        let svc = Transcripts::from_file(db).unwrap();
        for (origin, value, playable) in [
            ("recording", text.clone(), true),
            ("guest", text.clone(), false),
            ("recording", format!("{text}?extra"), false),
            (
                "recording",
                text.replace("derekbreden.com", "example.com"),
                false,
            ),
            (
                "recording",
                text.replace(NAME, "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.m4a"),
                false,
            ),
            (
                "recording",
                format!("{text}\"><script>bad()</script>"),
                false,
            ),
        ] {
            conn.execute(
                "UPDATE turns SET is_human=0, origin=?1, text=?2 WHERE id=1",
                [origin, &value],
            )
            .unwrap();
            let (status, _, body) =
                request(&svc, "/transcripts/s/all-ears/s1", Method::GET, None).await;
            assert_eq!(status, StatusCode::OK);
            let page = std::str::from_utf8(&body).unwrap();
            assert_eq!(page.contains(r#"<audio controls preload="none""#), playable);
            assert_eq!(page.contains(&format!(r#"src="{route}""#)), playable);
            assert_eq!(page.contains(&format!(r#"href="{route}""#)), playable);
            assert!(!page.contains("<script>bad()"));
        }
        conn.execute(
            "UPDATE turns SET origin='recording', text=?1 WHERE id=3",
            [text],
        )
        .unwrap();
        let (_, _, body) = request(&svc, "/transcripts/s/codex/s2", Method::GET, None).await;
        assert!(!std::str::from_utf8(&body).unwrap().contains("<audio"));
    }
}
