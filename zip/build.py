#!/usr/bin/env python3
"""Put everything on derekbreden.com into one dated zip for a person or an agent to keep.

    python3 zip/build.py --out <folder>      make it there, to look at
    python3 zip/build.py --upload            make it and publish it when something is new

Everything in it is already public: `site/` as it stands on GitHub, and the scrubbed transcripts
database that `transcripts/build.py` made for the site. The same words are there twice, once as
the website and once as plain text that a search through the folder can read. Standard library
only. `transcripts/publish.sh` runs this every four hours, and `door-zip` answers for the file.
"""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import fcntl
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import unicodedata
import zipfile

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO / "transcripts"))
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location("transcripts_build", REPO / "transcripts/build.py")
transcripts = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transcripts)

from pages import about, to_text, typed_lines  # noqa: E402

SITE = "https://derekbreden.com/"
GITHUB = "https://github.com/derekbreden/derekbreden.com.git"
DATABASE = transcripts.DEFAULT_OUT_DIR / "transcripts.sqlite3"
PREFIX = "zip"
START = "START-HERE.txt"
APPS = {"claude": "Claude", "claude_web": "Claude", "codex": "Codex", "antigravity": "Antigravity", "opencode": "OpenCode",
        "all-ears": "All Ears"}
TYPED = ("human", "queue_op", "attachment", "cli_input")
OTHERS = {"relay": "Another agent", "agent_brief": "The agent that asked", "system": "The app", "wrap_up_button": "Derek pressed Wrap up"}


# ---- the website

def git(*args: str, **options) -> bytes:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, **options).stdout


def published() -> str:
    """The commit visitors are being served. Asked of GitHub, so this checkout can be on
    anything at all."""
    commit = git("ls-remote", GITHUB, "refs/heads/main").split()[0].decode()
    have = subprocess.run(["git", "-C", str(REPO), "cat-file", "-e", f"{commit}^{{commit}}"], capture_output=True)
    if have.returncode:
        git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", GITHUB, commit)
    return commit


def website(commit: str) -> dict[str, bytes]:
    """Every file the site and its project list are made of, by its path in the repository."""
    files = {}
    with tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", commit, "site", "portfolio/sites.toml"))) as tar:
        for item in tar:
            if item.isfile():
                files[item.name] = tar.extractfile(item).read()
    return files


def picture(files: dict[str, bytes]):
    """Where a picture on a page is in the folder."""
    def where(address: str) -> str:
        path = address.removeprefix(SITE)
        return f"website/{path}" if path != address and f"site/{path}" in files else ""
    return where


def pages(files: dict[str, bytes]) -> tuple[dict[str, str], dict[str, str]]:
    """The pages a person would read, as text, and what each says it is. A page added to the
    site is in here from then on without anybody listing it."""
    words = typed_lines(files["site/words/index.html"].decode())
    said = {
        "words.txt": "\n\n".join("\n".join(group) for group in words) + "\n",
        "grail.txt": files["site/grail/words.txt"].decode(),
        "projects.txt": projects(tomllib.loads(files["portfolio/sites.toml"].decode())),
        "idioms.txt": idioms(json.loads(files["site/idioms/glossary.json"])),
    }
    abouts = {}
    for path, data in files.items():
        # `/digest/` shows its newest issue over again, and each issue is whole on its own page.
        found = re.fullmatch(r"site/((?!digest/)[^/]+|digest/[^/]+)/index\.html", path)
        name = f"{found.group(1)}.txt" if found else ""
        if name and name not in said and name != "transcripts.txt":
            html = data.decode()
            said[name] = to_text(html, f"{SITE}{found.group(1)}/", picture(files))
            abouts[name] = about(html)
    return said, abouts


def projects(listed: dict) -> str:
    out = ["# Derek’s projects\n"]
    for project in listed["project"]:
        out.append(
            f"## {project['name']}\n\n{project['medium']}. {address(project['url'])}\n\n"
            f"{project['about']}\n\nIn its picture: {project['alt']}\n"
        )
    return "\n".join(out)


def address(url: str) -> str:
    return url if url.startswith("http") else SITE + url.lstrip("/")


def idioms(glossary: dict) -> str:
    out = [f"# Design idioms\n\n{glossary['definition']} See them side by side at {glossary['url']}\n"]
    for entry in glossary["entries"]:
        shown = "\n".join(f"- {one['name']}: {one['example']}" for one in entry["interfaces"])
        out.append(
            f"## {entry['term']}\n\n{entry['definition']}\n\n{shown}\n\n{entry['question']}\n\n"
            f"{entry['observation']}\n\n{entry['implication']}\n"
        )
    return "\n".join(out).replace("\xa0", " ")


# ---- the transcripts

def slug(text: str, most: int = 60) -> str:
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    words = re.sub(r"[^a-z0-9.]+", "-", plain).strip("-.")
    if len(words) > most:
        words = words[:most].rsplit("-", 1)[0]
    return words.strip("-.") or "untitled"


def said_at(stamp: str) -> str:
    when = transcripts.central(stamp)
    if not when:
        return ""
    return f"{when:%b} {when.day}, {when.year}, {when.hour % 12 or 12}:{when:%M} {'am' if when.hour < 12 else 'pm'}"


def day_of(session: sqlite3.Row) -> str:
    when = transcripts.central(session["started_at"])
    return f"{when:%Y-%m-%d}" if when else "undated"


def code(session_id: str) -> str:
    return hashlib.sha256(session_id.encode()).hexdigest()[:8]


def file_for(session: sqlite3.Row) -> str:
    """One conversation, one file, named so that a list of files already says something."""
    day = day_of(session)
    kind = "helpers" if session["is_subagent"] else "conversations"
    return (
        f"transcripts/{kind}/{day[:7]}/{day}-{slug(session['repo'], 30)}-"
        f"{slug(session['title'])}-{code(session['id'])}.txt"
    )


def speaker(turn: sqlite3.Row, app: str) -> str:
    if app == "All Ears" and turn["origin"] == "test_answer":
        return "All Ears test answer"
    if turn["is_human"]:
        return "Derek"
    if turn["role"] == "assistant":
        return app
    if turn["origin"] in TYPED:
        return "Derek, copied from an earlier conversation"
    return OTHERS.get(turn["origin"], turn["origin"].replace("_", " "))


def web(session_id: str) -> str:
    runtime, _, rest = session_id.partition(":")
    return f"{SITE}transcripts/s/{runtime}/{transcripts.urllib.parse.quote(rest, safe='/')}"


def conversations(database: Path):
    """Yields (path, text, when it ended) for every conversation, then for the lists of them."""
    db = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        sessions = {row["id"]: row for row in db.execute("SELECT * FROM sessions ORDER BY started_at, id")}
        path = {key: file_for(row) for key, row in sessions.items()}
        lists = {"conversations": io.StringIO(), "helpers": io.StringIO()}
        rows = {kind: csv.writer(sheet, lineterminator="\n") for kind, sheet in lists.items()}
        for sheet in rows.values():
            sheet.writerow(["date", "project", "app", "model", "messages from Derek", "messages", "title", "file", "address"])
        typed: dict[str, list[str]] = {}

        for key, row in sessions.items():
            app = APPS.get(row["runtime"], "AI")
            started, ended = said_at(row["started_at"]), said_at(row["ended_at"])
            head = [f"# {row['title'].strip()}", "", " · ".join(filter(None, [row["repo"], app, row["model"]]))]
            head.append(started if started == ended else f"{started} to {ended}")
            head.append(web(key))
            if row["parent_id"] in path:
                head.append(f"Started by {path[row['parent_id']]}")
            out = ["\n".join(head)]
            for turn in db.execute("SELECT * FROM turns WHERE session_id = ? ORDER BY seq, id", (key,)):
                when = said_at(turn["timestamp"])
                # Preserve the site's anchors, including gaps in the public sequence.
                out.append(f"=== {speaker(turn, app)} · {when} · #turn-{turn['seq']} ===\n\n{turn['text'].strip()}")
                if turn["is_human"]:
                    # Only a code for the conversation. Its name and project here would answer a
                    # search for words he never typed.
                    typed.setdefault(turn["month"] or "undated", []).append(
                        (turn["timestamp"], f"=== {when} · {code(key)} ===\n\n{turn['text'].strip()}")
                    )
            yield path[key], "\n\n".join(out) + "\n", row["ended_at"]
            rows["helpers" if row["is_subagent"] else "conversations"].writerow([
                day_of(row), row["repo"], app, row["model"], row["human_turns"], row["turn_count"],
                row["title"].strip(), path[key], web(key),
            ])

        for month, said in sorted(typed.items()):
            said.sort(key=lambda one: one[0])
            title = f"# Everything Derek typed, {month}"
            yield f"transcripts/derek-typed/{month}.txt", "\n\n".join([title, *(text for _, text in said)]) + "\n", said[-1][0]
        for kind, sheet in lists.items():
            # Excel reads a list without the mark at its start as something other than UTF-8.
            yield f"transcripts/{kind}.csv", "\ufeff" + sheet.getvalue(), None
    finally:
        db.close()


def counts(database: Path) -> dict[str, int]:
    db = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
    try:
        ask = {
            "conversations": "SELECT count(*) FROM sessions WHERE NOT is_subagent",
            "helpers": "SELECT count(*) FROM sessions WHERE is_subagent",
            "messages": "SELECT count(*) FROM turns WHERE is_human",
        }
        return {name: db.execute(query).fetchone()[0] for name, query in ask.items()}
    finally:
        db.close()


# ---- the page to open first

def section(guide: str, title: str) -> str:
    """One part of the site's own guide, so that a fact about Derek is written in one place."""
    found = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", guide, re.S | re.M)
    if not found:
        raise ValueError(f"site/llms.txt has no part called {title!r}")
    return found.group(1).strip()


def start_here(guide: str, now: datetime, counted: dict, abouts: dict[str, str]) -> str:
    template = (HERE / START).read_text()
    # A page nobody has written a line for yet is listed under its own description.
    new = [(name, says) for name, says in sorted(abouts.items()) if re.match(r"[^/]+/?", name).group() not in template]
    known = {
        "more pages": "".join(f"{name:<16}  {says}\n" for name, says in new),
        "date": f"{now:%b} {now.day}, {now.year}",
        "time": f"{now.hour % 12 or 12}:{now:%M} {'am' if now.hour < 12 else 'pm'}",
        "in short": section(guide, "In short"),
        "how to reach him": section(guide, "How to reach him"),
        "not here": section(guide, "What isn’t here"),
        **{name: f"{count:,}" for name, count in counted.items()},
    }
    return re.sub(r"\{([a-z ]+)\}", lambda m: known[m.group(1)], template)


# ---- the zip

def check(name: str, text: str) -> None:
    for rule, pattern in transcripts.VERIFY_FORBIDDEN:
        if pattern.search(text):
            raise ValueError(f"{name} holds something that never goes out ({rule})")


def make(out: Path, database: Path, commit: str, now: datetime) -> dict:
    """Writes the zip into `out` and says what it is."""
    day = f"{now:%Y-%m-%d}"
    folder = f"derekbreden-as-of-{day}"
    files = website(commit)
    # What tells one zip from the next. The page to open first says the time, so only its
    # wording counts.
    contents = hashlib.sha256((HERE / START).read_bytes())
    counted = counts(database)

    with zipfile.ZipFile(out / f"{folder}.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        def add(name: str, data: bytes, when: datetime | None = None) -> None:
            entry = zipfile.ZipInfo(f"{folder}/{name}", (when or now).timetuple()[:6])
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, data)
            if name != START:
                contents.update(f"{name}\0{hashlib.sha256(data).hexdigest()}\n".encode())

        said, abouts = pages(files)
        for name, text, ended in conversations(database):
            check(name, text)
            add(name, text.encode(), transcripts.central(ended))
        for name in transcripts.recordings.listed(database):
            add("transcripts/audio/" + name, transcripts.recordings.read(name))
        guide = files["site/llms.txt"].decode()
        said[START] = start_here(guide, now, counted, abouts)
        for name in ("AGENTS.md", "CLAUDE.md"):
            said[name] = f"This folder is about Derek Bredensteiner. {START} says what is in it and how to search it.\n"
        for name, text in said.items():
            check(name, text)
            add(name, text.encode())
        for path, data in files.items():
            if path.startswith("site/"):
                add("website/" + path.removeprefix("site/"), data)
        names = [entry.filename for entry in archive.infolist()]
        if len(set(names)) != len(names):
            raise ValueError("two files in the zip have the same name")

    made_zip = out / f"{folder}.zip"
    with made_zip.open("rb") as file:
        sha256 = hashlib.file_digest(file, "sha256").hexdigest()
    return {
        "schema_version": "1",
        "as_of": day,
        "built_at": now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "name": made_zip.name,
        "bytes": made_zip.stat().st_size,
        "sha256": sha256,
        "contents_sha256": contents.hexdigest(),
        "conversations": counted["conversations"],
        "commit": commit,
        "object": f"{PREFIX}/latest.zip",
    }


def upload(made: Path, manifest: dict) -> bool:
    """Puts the zip where the machines look, unless today's already holds the same things."""
    token = os.environ.get("DOOR_R2_TOKEN", "").strip()
    if not token:
        raise RuntimeError("DOOR_R2_TOKEN is not set (run via `lockbox run -e door-r2 -- ...`)")
    keys = (transcripts._cf_token_id(transcripts.R2_ACCOUNT_ID, token), hashlib.sha256(token.encode()).hexdigest())

    def ask(method: str, key: str, body: bytes = b"", kind: str | None = None) -> tuple[int, bytes]:
        return transcripts._r2_request(
            method, transcripts.R2_ACCOUNT_ID, transcripts.R2_BUCKET, key, *keys, body=body, content_type=kind
        )

    code, raw = ask("GET", f"{PREFIX}/manifest.json")
    if code == 200:
        there = json.loads(raw)
        if all(there.get(field) == manifest[field] for field in ("as_of", "contents_sha256")):
            return False
    # The manifest goes second: a machine fetches the zip only when the manifest names a new one.
    for key, body, kind in (
        (manifest["object"], made.read_bytes(), "application/zip"),
        (f"{PREFIX}/manifest.json", (json.dumps(manifest, indent=2) + "\n").encode(), "application/json"),
    ):
        code, said = ask("PUT", key, body, kind)
        if code not in (200, 201):
            raise RuntimeError(f"R2 PUT {key} failed: HTTP {code} {said[:200]!r}")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, help="leave the zip in this folder")
    parser.add_argument("--upload", action="store_true", help="publish it")
    parser.add_argument("--commit", help="use this commit of the site in place of the one on GitHub")
    args = parser.parse_args()
    if not args.out and not args.upload:
        parser.error("say --out, --upload or both")

    # The transcripts job rewrites the database under this same lock.
    transcripts.DEFAULT_OUT_DIR.mkdir(parents=True, exist_ok=True)
    with (transcripts.DEFAULT_OUT_DIR / "publish.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with tempfile.TemporaryDirectory(prefix="derekbreden-zip-") as scratch:
            out = args.out or Path(scratch)
            manifest = make(out, DATABASE, args.commit or published(), datetime.now(transcripts.CT_TZ))
            size = f"{manifest['name']}, {manifest['bytes'] / 1e6:.1f} MB, {manifest['conversations']:,} conversations"
            if not args.upload:
                print(f"Made {size}")
            elif upload(out / manifest["name"], manifest):
                print(f"Published {size}")
            else:
                print(f"Today’s zip already has everything: {size}")


if __name__ == "__main__":
    main()
