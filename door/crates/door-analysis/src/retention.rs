//! Each recording spans several uploads, and each upload can share a batch with
//! unrelated traffic. Retire a whole view at once and retry its archive writes
//! from a queue containing only measurements. Either server can finish a batch.

use std::collections::BTreeMap;
use std::io::Write;

use object_store::path::Path;
use object_store::{ObjectStore, ObjectStoreExt, PutMode, UpdateVersion};
use rusqlite::{Connection, OptionalExtension, Transaction, params};
use serde_json::Value;

use crate::{AnalysisError, Inner, ingest};

// Visit IDs belong to a particular build of the database. Reattach by visitor
// and time when replaying the archive, just as for newly measured recordings.
const COLUMNS: &str = "visitor view site path first_ts last_ts verdict note pieces events dropped unread \
    webdriver framed width height doc_height open_ms visible_ms moves move_ms distance presses touches \
    touch_moves wheels keys scrolls scrolls_alone depth untrusted";

// Replaying an archive must extend the visit at each upload's original time.
// Giving the first piece the final timestamp can merge two separate visits.
pub(crate) fn extend_expired(
    tx: &Transaction<'_>,
    visitor: &str,
    view: &str,
    ts: i64,
) -> Result<bool, AnalysisError> {
    let updated = tx
        .prepare_cached(
            "UPDATE hands SET first_ts=min(first_ts, ?3), last_ts=max(last_ts, ?3)
         WHERE visitor=?1 AND view=?2 AND expired=1 RETURNING visit_id",
        )?
        .query_row(params![visitor, view, ts], |r| {
            r.get::<_, Option<String>>(0)
        })
        .optional()?;
    if let Some(Some(id)) = &updated {
        ingest::refresh_visit(tx, id)?;
    }
    Ok(updated.is_some())
}

pub(crate) fn restore(tx: &Transaction<'_>, summary: &Value, ts: i64) -> Result<(), AnalysisError> {
    // An unrecognised recorder format never contributed a measurement.
    if summary == &serde_json::json!({}) {
        return Ok(());
    }
    let visitor = summary.get("visitor").and_then(Value::as_str);
    let view = summary.get("view").and_then(Value::as_str);
    let (Some(visitor), Some(view)) = (visitor, view) else {
        return Err(AnalysisError::Task("invalid recording summary".into()));
    };
    if extend_expired(tx, visitor, view, ts)? {
        return Ok(());
    }
    let (known, first, last) = tx
        .prepare_cached(
            "SELECT visit_id, first_ts, last_ts FROM hands WHERE visitor=?1 AND view=?2",
        )?
        .query_row([visitor, view], |r| {
            Ok((
                r.get::<_, Option<String>>(0)?,
                r.get::<_, i64>(1)?,
                r.get::<_, i64>(2)?,
            ))
        })
        .optional()?
        .unwrap_or((None, ts, ts));
    let visit = match known {
        Some(id) => Some(id),
        None => ingest::find_visit(tx, visitor, first.min(ts))?,
    };
    let names = COLUMNS.split_whitespace().collect::<Vec<_>>();
    let values = names
        .iter()
        .map(|name| match *name {
            "first_ts" => "?3".to_owned(),
            "last_ts" => "?4".to_owned(),
            _ => format!("json_extract(?1, '$.{name}')"),
        })
        .collect::<Vec<_>>();
    let sql = format!(
        "INSERT OR REPLACE INTO hands ({}, visit_id, expired) VALUES ({}, ?2, 1)",
        names.join(", "),
        values.join(", ")
    );
    tx.prepare_cached(&sql)?.execute(params![
        summary.to_string(),
        visit,
        first.min(ts),
        last.max(ts)
    ])?;
    if let Some(id) = visit {
        ingest::refresh_visit(tx, &id)?;
    }
    Ok(())
}

type Batch = BTreeMap<String, Value>;

fn pending(conn: &mut Connection, now: i64) -> Result<BTreeMap<String, Batch>, AnalysisError> {
    let cutoff = now.saturating_sub(door_record::hand::RETENTION_US);
    let tx = conn.transaction()?;
    let fields = COLUMNS
        .split_whitespace()
        .map(|name| format!("'{name}',h.{name}"))
        .collect::<Vec<_>>();
    let archive = format!(
        "UPDATE recording_sources AS s SET summary=json_object({}) \
         FROM hand_pieces p JOIN hands h USING (visitor,view) \
         WHERE s.id=p.id AND (h.first_ts<=?1 OR h.expired=1)",
        fields.join(", ")
    );
    tx.prepare_cached(&archive)?.execute([cutoff])?;
    // Even a body that could not be measured must leave object storage.
    tx.execute(
        "UPDATE recording_sources SET summary='{}' WHERE ts<=?1 AND summary IS NULL",
        [cutoff],
    )?;
    tx.execute(
        "UPDATE hands SET expired=1 WHERE expired=0 AND first_ts<=?1",
        [cutoff],
    )?;
    let removed = tx.execute(
        "DELETE FROM hand_pieces AS p WHERE EXISTS
         (SELECT 1 FROM hands h WHERE h.visitor=p.visitor AND h.view=p.view AND h.expired=1)",
        [],
    )?;
    if removed != 0 {
        tx.execute(
            "INSERT OR REPLACE INTO meta(k,v) VALUES('recording_checkpoint','1')",
            [],
        )?;
    }
    tx.commit()?;
    // A reader can pin the old WAL pages past a successful secure_delete.
    // Retry the checkpoint even after a restart or an empty poll.
    if conn
        .prepare_cached("SELECT 1 FROM meta WHERE k='recording_checkpoint'")?
        .exists([])?
    {
        let busy: i64 = conn.query_row("PRAGMA wal_checkpoint(TRUNCATE)", [], |r| r.get(0))?;
        if busy == 0 {
            conn.execute("DELETE FROM meta WHERE k='recording_checkpoint'", [])?;
        }
    }
    let mut batches = BTreeMap::<String, Batch>::new();
    let mut stmt = conn.prepare_cached(
        "SELECT object_key,id,summary FROM recording_sources WHERE summary IS NOT NULL",
    )?;
    let mut rows = stmt.query([])?;
    while let Some(row) = rows.next()? {
        let summary = serde_json::from_str(&row.get::<_, String>(2)?)
            .map_err(|_| AnalysisError::Task("unreadable recording summary".into()))?;
        batches
            .entry(row.get(0)?)
            .or_default()
            .insert(row.get(1)?, summary);
    }
    Ok(batches)
}

// Keep other lines byte for byte, including records from a newer build. Never
// replace an object read only in part or one missing an expected record.
fn rewrite(data: &[u8], batch: &Batch) -> Result<Option<Vec<u8>>, AnalysisError> {
    let decoded = ingest::decompress(data)?;
    let mut output = Vec::new();
    let mut changed = false;
    let mut missing = batch.keys().collect::<std::collections::HashSet<_>>();
    for line in decoded.split_inclusive(|c| *c == b'\n') {
        let mut record: Value = match serde_json::from_slice(line) {
            Ok(v) => v,
            Err(_) => {
                output.write_all(line)?;
                continue;
            }
        };
        let Some((id, summary)) = record
            .get("id")
            .and_then(Value::as_str)
            .and_then(|id| batch.get_key_value(id))
        else {
            output.write_all(line)?;
            continue;
        };
        missing.remove(id);
        if let Some(obj) = record.as_object_mut()
            && obj.remove("hand").is_some()
        {
            obj.insert("hand_summary".into(), summary.clone());
            serde_json::to_writer(&mut output, &record).map_err(std::io::Error::other)?;
            output.push(b'\n');
            changed = true;
        } else if record.get("hand_summary").is_some() {
            output.write_all(line)?;
        } else {
            return Err(AnalysisError::Task(
                "recording has no body or summary".into(),
            ));
        }
    }
    if !missing.is_empty() {
        return Err(AnalysisError::Task("incomplete recording batch".into()));
    }
    if !changed {
        return Ok(None);
    }
    Ok(Some(zstd::stream::encode_all(output.as_slice(), 3)?))
}

async fn expire_object(
    store: &dyn ObjectStore,
    key: &str,
    batch: &Batch,
) -> Result<(), AnalysisError> {
    let path = Path::from(key);
    let object = store.get(&path).await?;
    let version = UpdateVersion {
        e_tag: object.meta.e_tag.clone(),
        version: object.meta.version.clone(),
    };
    if let Some(bytes) = rewrite(&object.bytes().await?, batch)? {
        let data = object_store::PutPayload::from(bytes);
        // If the other server retired a different view in the same batch,
        // retry from the new object on the next pass.
        match store
            .put_opts(&path, data.clone(), PutMode::Update(version).into())
            .await
        {
            Ok(_) => (),
            // The development store on local disk has just one writer.
            Err(object_store::Error::NotImplemented { implementer, .. })
                if implementer.starts_with("LocalFileSystem(") =>
            {
                store.put(&path, data).await?;
            }
            Err(e) => return Err(e.into()),
        }
    }
    Ok(())
}

impl Inner {
    pub(super) async fn expire_recordings(&self, now: i64) -> Result<(), AnalysisError> {
        let batches = self.with_writer(move |w| pending(&mut w.conn, now)).await?;
        let mut failure = None;
        for (key, batch) in batches {
            if self.stopping.load(std::sync::atomic::Ordering::Relaxed) {
                break;
            }
            if let Err(err) = expire_object(self.store.as_ref(), &key, &batch).await {
                failure = Some(err);
                continue;
            }
            self.with_writer(move |w| {
                w.conn.execute(
                    "DELETE FROM recording_sources WHERE object_key=?1 AND summary IS NOT NULL",
                    [key],
                )?;
                Ok(())
            })
            .await?;
        }
        failure.map_or(Ok(()), Err)
    }
}
