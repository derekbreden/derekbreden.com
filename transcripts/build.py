#!/usr/bin/env python3
"""Build a scrubbed, read-only SQLite FTS5 archive of Derek's AI conversations
and upload it to Cloudflare R2 for door to serve on derekbreden.com/transcripts.

Standard library only (plus `zstd` CLI for compression and optional `gh` CLI to discover
newly created public repos). `knew.py` counts the times someone pretends to have known.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
from datetime import datetime, timezone
import fcntl
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

import knew
import recordings
from publication import Publication, conversation_text

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INDEX_DB = Path.home() / ".local/share/transcript-index/index.db"
DEFAULT_OUT_DIR = Path.home() / ".cache/derekbreden-transcripts"
DEFAULT_STATS_PATH = REPO_ROOT / "site/transcripts/stats.json"

R2_ACCOUNT_ID = "e74c6ab34db572feede34d4b76bc3256"
R2_BUCKET = "door-records"
R2_PREFIX = "transcripts"
CLOUDFLARE_API = "https://api.cloudflare.com/client/v4"
SCHEMA_VERSION = "1"
CT_TZ = ZoneInfo("America/Chicago")
PERSONAL_CLI_ROOT = Path.home() / "Developer"

# Confirmed public repos under github.com/derekbreden (augmented dynamically via `gh` when available).
KNOWN_PUBLIC_REPOS = {
    "homesodamachine",
    "bomcad",
    "familycardhouse",
    "derekbreden.com",
    "harness",
    "howmuchshouldichargefor.com",
    "shortbigwords",
    "nobody-home",
    "truce-web",
    "calipers",
    "browser-tools",
    "polite-confessions",
    "meremetaphor",
    "gametable",
    "repo-replay",
    "shuffler",
    "jsonl2md",
    "good-and-evil-concepts",
    "mithril-myth",
    "htmelf",
    "PersistentLog",
}

# Historical project names / early markdown archives belonging to public repos.
REPO_ALIASES = {
    "soda-flavor-injector": "homesodamachine",
    "hsm": "homesodamachine",
    "may20chats": "homesodamachine",
    "may24chats": "homesodamachine",
    "samples": "homesodamachine",
}

# These folders are never public repositories. Conversation permission is separate.
PRIVATE_PROJECTS = {
    "biography",
    "home",
    "claude-ai",
    "claude-memory",
    "Derek's Psychology",
    "Developer",
    "",
}

PRIVATE_PATH_RE = re.compile(r"(?:/Users/[^/\s]+)?/Developer/(?:biography|home)(?:/|\b)", re.I)

# Scrubbing patterns applied to all published text and titles.
SCRUB_RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z0-9 ]*PRIVATE KEY-----"), "[redacted private key]"),
    (re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b"), "[redacted key]"),
    (re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"), "[redacted token]"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "[redacted token]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[redacted key]"),
    (re.compile(r"\b(Bearer\s+)[A-Za-z0-9._~+/=-]{25,}\b"), r"\1[redacted]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@(?:gmail|yahoo|icloud|hotmail|outlook|me|mac|proton|protonmail)\.[A-Za-z]{2,}\b", re.I), "[redacted email]"),
    (re.compile(r"(?<!\d)(?:\+1[-.\s]?)?\([2-9]\d{2}\)[-.\s]?\d{3}[-.\s]\d{4}(?!\d)"), "[redacted phone]"),
    (re.compile(r"(?<!\d)(?:\+1[-.\s])[2-9]\d{2}[-.\s]\d{3}[-.\s]\d{4}(?!\d)"), "[redacted phone]"),
    (re.compile(r"(?i)(?:phone|cell|tel|call|text)\s*[:#]?\s*[2-9]\d{2}[-.\s]\d{3}[-.\s]\d{4}\b"), "[redacted phone]"),
    (PRIVATE_PATH_RE, "~/[private]"),
    (re.compile(r"/Users/derekbredensteiner/"), "~/"),
    (re.compile(r"/Users/derekbredensteiner\b"), "~"),
]

# Post-build fail-closed leak verification patterns.
VERIFY_FORBIDDEN: list[tuple[str, re.Pattern[str]]] = [
    ("private_key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("api_key_sk", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{24,}\b")),
    ("github_pat", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_repo_path", PRIVATE_PATH_RE),
]

EXPLETIVE_RE = re.compile(
    r"\b("
    r"motherfuck(?:er|ers|ing)?|clusterfuck|fuck(?:ing|ed|er|ers|s|up|ups)?|"
    r"bullshit(?:ting)?|shit(?:ty|tier|tiest|ting|s|show|hole|load)?|"
    r"goddamn(?:it|ed)?|damn(?:ed|it|ing)?|"
    r"asshole(?:s)?|dumbass|jackass|smartass|half-?ass(?:ed)?|"
    r"crap(?:py|pier|s)?|piss(?:ed|ing)?|bitch(?:es|ing|ed|y)?|bastard(?:s)?|wtf|hell"
    r")\b",
    re.I,
)
HELL_EXCLAM_RE = re.compile(
    r"(?:what|who|where|why|how)\s+the\s+hell|the\s+hell\b|\bhell\s+(?:no|yeah|yes)|\b(?:bloody|in|like|as|to)\s+hell\b",
    re.I,
)
PRAISE_DAMN_RE = re.compile(
    r"\bdamn\s+(?:good|crisp|clean|nice|sight|simple|well|cool|close|fast|great|printable|solid|smart|fine)\b",
    re.I,
)
POLITE_RE = re.compile(r"\b(please|thanks|thank you|sorry|appreciate)\b", re.I)

FAMILY_ORDER = [
    ("damn", "damn*", "#e08b28"),
    ("hell", "hell", "#1d63b8"),
    ("shit", "shit*", "#b84625"),
    ("fuck", "fuck*", "#e03c28"),
    ("crap", "crap*", "#6b7d65"),
    ("other", "other", "#8a8275"),
]

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def family_of(word: str) -> str:
    w = word.lower()
    if "fuck" in w:
        return "fuck"
    if "shit" in w:
        return "shit"
    if "damn" in w:
        return "damn"
    if w == "hell":
        return "hell"
    if "crap" in w:
        return "crap"
    return "other"


def scrub(text: str | None) -> str:
    if not text:
        return ""
    out = text
    for pat, repl in SCRUB_RULES:
        if repl == "[redacted token]" and "gh" not in out and "github_pat_" not in out:
            continue
        if repl == "[redacted key]" and "sk-" not in out and "AKIA" not in out:
            continue
        if repl == "~/[private]" and "/developer/" not in out.lower():
            continue
        if repl == "[redacted email]" and "@" not in out:
            continue
        if repl == "[redacted phone]" and not re.search(r"\d{3}", out):
            continue
        out = pat.sub(repl, out)
    return out


def discover_public_repos(use_gh: bool = True) -> set[str]:
    repos = set(KNOWN_PUBLIC_REPOS)
    if not use_gh or not shutil.which("gh"):
        return repos
    try:
        proc = subprocess.run(
            ["gh", "repo", "list", "derekbreden", "--visibility", "public", "--limit", "100", "--json", "name"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            for row in json.loads(proc.stdout):
                name = (row.get("name") or "").strip()
                if name and name not in PRIVATE_PROJECTS:
                    repos.add(name)
    except Exception:
        pass
    return repos


def resolve_public_repo(project: str | None, cwd: str | None, public_repos: set[str]) -> str | None:
    p = (project or "").strip()
    c = (cwd or "").strip()
    if p in PRIVATE_PROJECTS and not c:
        return None
    if p in ("biography", "home", "claude-ai", "claude-memory", "Derek's Psychology"):
        return None
    if PRIVATE_PATH_RE.search(c):
        return None
    if p in public_repos:
        return p
    if p in REPO_ALIASES:
        return REPO_ALIASES[p]
    if p == "Developer":
        return None
    for repo in public_repos:
        if re.search(rf"/Developer/{re.escape(repo)}(?:/|$)", c):
            return repo
    return None


FENCED_CODE = re.compile(r"```[\s\S]*?```")
QUOTED_LINE = re.compile(r"^[ \t]*>.*$", re.M)


def find_expletives(text: str) -> list[tuple[str, str, int, int]]:
    """Return list of (family, exact_lower, start, end) in non-code-fenced prose."""
    clean = FENCED_CODE.sub(lambda m: " " * (m.end() - m.start()), text)
    hits: list[tuple[str, str, int, int]] = []
    for m in EXPLETIVE_RE.finditer(clean):
        w = m.group(1).lower()
        if w == "hell":
            ctx = clean[max(0, m.start() - 25) : m.end() + 25]
            if not HELL_EXCLAM_RE.search(ctx):
                continue
        hits.append((family_of(w), w, m.start(), m.end()))
    return hits


def central(ts: str | None) -> datetime | None:
    """The time on Derek's clock. An evening chat is already tomorrow's in UTC."""
    try:
        dt = datetime.fromisoformat((ts or "").replace("Z", "+00:00"))
        return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).astimezone(CT_TZ)
    except (ValueError, OverflowError):
        return None


def codex_exec_sessions(path: Path) -> set[str]:
    """Noninteractive jobs can have user-role prompts even without a parent thread."""
    if not path.is_file():
        return set()
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        return {f"codex:{row[0]}" for row in db.execute("SELECT id FROM threads WHERE source = 'exec'")}
    finally:
        db.close()


def human_input(origin: str, cwd: str | None) -> bool:
    # Match transcript-index --human-only. Phone conversations also arrive via the CLI.
    if origin == "cli_input":
        return bool(cwd) and Path(cwd).is_relative_to(PERSONAL_CLI_ROOT)
    return origin in ("human", "queue_op", "attachment")


def human_prose(text: str) -> str:
    """Leave the archive intact, but don't attribute client labels or selections to Derek."""
    if text.startswith("# Selected text:\n") and "\n## My request:\n" in text:
        text = text.partition("\n## My request:\n")[2]
    text = re.sub(r"^\[Attached(?: image|: [^\n]+)\]\s*$", "", text, flags=re.M).lstrip()
    text = re.sub(r"^\[Chat Mode — Intellectual Partner\][\s\S]*?\n---\n+", "", text)
    text = re.sub(r"\n\[Attached files on Mac:\n[\s\S]*?\]\s*$", "", text)
    return text.replace("@[Quote]", " ")


def word_count(text: str) -> int:
    """Apply the same prose boundaries on both sides of the conversation."""
    return len(QUOTED_LINE.sub("", FENCED_CODE.sub(" ", text)).split())


# What an app shows when nobody named the chat.
NO_NAME_RE = re.compile(
    r"^(?:Side chat|Untitled session|[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}(/agent-\w+)?)$", re.I
)

# A name is one line of plain words. `[value](NAME)` with no address in it stays as it is.
NAME_MARKS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\A# (?:Files mentioned by the user|Selected text):.*?## My request:?\s*", re.S), ""),
    (re.compile(r"!?\[([^\]\n]+)\]\((?:\w+:|[~/.#]|[\w.-]+/)[^)\s]*\)?"), r"\1"),
    (re.compile(r"https?://(?:www\.)?([\w.-]+)\S*"), r"\1"),
    (re.compile(r"(?:~|/(?:Users|private|tmp))(?:/[\w@.+-]+)*/([\w@.+-]+)"), r"\1"),
    (re.compile(r"</?([A-Za-z][\w-]*)>"), r"\1"),
    (re.compile(r"\*\*|`"), ""),
    (re.compile(r"^\s*(?:#+|>|-)\s+", re.M), ""),
]


def plain_name(title: str, limit: int = 160) -> str:
    """Take the marks off a name and end it at a whole word."""
    for pat, repl in NAME_MARKS:
        title = pat.sub(repl, title)
    title = " ".join(title.strip().partition("\n")[0].split())
    if len(title) > limit:
        title = title[:limit + 1].rsplit(" ", 1)[0].rstrip(" ,;:·—–-(") + "…"
    return title


def build_snippet(text: str, start: int, end: int, radius: int = 75) -> str:
    s = max(0, start - radius)
    e = min(len(text), end + radius)
    frag = re.sub(r"\s+", " ", text[s:e]).strip()
    frag = re.sub(r"^@\[Quote\]\s*", "", frag)
    if s > 0:
        frag = "…" + frag
    if e < len(text):
        frag = frag + "…"
    return frag[:220]


def ensure_local_index_fresh(refresh: bool) -> None:
    if not refresh:
        return
    if shutil.which("transcript-index"):
        subprocess.run(["transcript-index", "update"], check=False, timeout=180)


def month_range(first: str, last: str) -> list[str]:
    start, end = (int(m[:4]) * 12 + int(m[5:]) - 1 for m in (first, last))
    return [f"{n // 12:04d}-{n % 12 + 1:02d}" for n in range(start, end + 1)]


def private_sessions() -> set[str]:
    """Local exceptions stay off the public site and out of its source tree."""
    path = Path.home() / ".config/transcript-publish/private-sessions.txt"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return set()
    return {line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")}


def public_sessions(rows, repos: set[str], excluded: set[str], *, personal: bool = False) -> dict[str, tuple[str, sqlite3.Row]]:
    """In the full archive a starting project supplies a label, never a veto."""
    by_id = {(row["runtime"], row["session_id"]): row for row in rows}
    selected = {}
    visited = set()

    def visit(row):
        key = row["session_key"]
        if key in visited:
            return selected.get(key)
        visited.add(key)
        # The importer gives automatic notes their own namespace. An ordinary
        # conversation in a folder of the same name is still a conversation.
        if key in excluded or key.startswith("claude_web:memory/"):
            return None
        project = (row["project"] or "").strip()
        cwd = (row["cwd"] or "").strip()
        repo = resolve_public_repo(project, cwd, repos)
        if personal and not repo:
            # Never expose an arbitrary folder name as a public category.
            repo = {"Developer": "Developer", "biography": "biography", "claude-ai": "claude-ai"}.get(project, "personal")
        if row["is_subagent"] and row["parent_id"]:
            # Evaluate every ancestor before accepting even a direct repo match.
            # Missing or cyclic ancestry cannot confer publication rights.
            parent = by_id.get((row["runtime"], row["parent_id"]))
            source = visit(parent) if parent is not None else None
            if not source:
                return None
            if not repo:
                # Only a genuinely unassigned aide may inherit a public project.
                if project or PRIVATE_PATH_RE.search(cwd):
                    return None
                repo = source[0]
        if repo:
            selected[key] = (repo, row)
        return selected.get(key)

    for row in rows:
        visit(row)
    return selected


def cleaned_batch(policy: Publication, batch: list[tuple]) -> list[str]:
    return [
        policy.clean(scrub(conversation_text(text, origin, runtime)), key, seq)
        for key, seq, origin, runtime, text in batch
    ]


def dialogue_rows(cur, selected, policy: Publication):
    """Keep the order of the source while cleaning a bounded number of turns at once."""
    def batches():
        while rows := cur.fetchmany(1000):
            rows = [r for r in rows if r["session_key"] in selected]
            texts = [(r["session_key"], r["seq"], r["origin"], selected[r["session_key"]][1]["runtime"],
                      r["text"] or "") for r in rows]
            if rows:
                yield rows, texts

    if len(selected) < 1000 or not policy.personal:
        for rows, texts in batches():
            yield from zip(rows, cleaned_batch(policy, texts), strict=True)
        return

    with ProcessPoolExecutor(max_workers=3) as pool:
        pending = deque()
        for rows, texts in batches():
            pending.append((rows, pool.submit(cleaned_batch, policy, texts)))
            if len(pending) == 5:
                ready, result = pending.popleft()
                yield from zip(ready, result.result(), strict=True)
        for ready, result in pending:
            yield from zip(ready, result.result(), strict=True)


def build_archive(
    index_db: Path,
    out_db: Path,
    stats_out: Path | None,
    use_gh: bool = True,
    publication: Publication | None = None,
) -> dict:
    policy = publication or Publication()
    public_repos = discover_public_repos(use_gh=use_gh)
    automated = codex_exec_sessions(Path.home() / ".codex/state_5.sqlite") if index_db == DEFAULT_INDEX_DB else set()
    src = sqlite3.connect(f"file:{index_db}?mode=ro", uri=True)
    src.row_factory = sqlite3.Row

    # Select conversations first. Keep every excluded parent’s entire tree private.
    all_rows = src.execute(
        """
        SELECT session_key, runtime, session_id, parent_id, is_subagent, title,
               project, cwd, model, started_at, ended_at, turn_count
        FROM sessions
        """
    ).fetchall()

    excluded = private_sessions() | policy.exclude
    selected = public_sessions(all_rows, public_repos, excluded, personal=policy.personal)
    if policy.personal:
        policy.protect_copies(src, excluded)

    def clean(key: str, text: str | None, seq: int = 0) -> str:
        return policy.clean(scrub(text), key, seq)

    # Prepare destination DB atomically in a temp file beside out_db.
    out_db.parent.mkdir(parents=True, exist_ok=True)
    tmp_db = out_db.with_suffix(".sqlite3.tmp")
    if tmp_db.exists():
        tmp_db.unlink()

    dst = sqlite3.connect(str(tmp_db))
    dst.executescript(
        """
        PRAGMA page_size = 4096;
        PRAGMA journal_mode = OFF;
        PRAGMA synchronous = OFF;
        PRAGMA temp_store = MEMORY;

        CREATE TABLE meta (
            k TEXT PRIMARY KEY,
            v TEXT NOT NULL
        );

        CREATE TABLE sessions (
            id TEXT PRIMARY KEY,
            runtime TEXT NOT NULL,
            repo TEXT NOT NULL,
            is_subagent INTEGER NOT NULL,
            parent_id TEXT,
            title TEXT NOT NULL,
            model TEXT,
            started_at TEXT,
            ended_at TEXT,
            month TEXT,
            turn_count INTEGER NOT NULL DEFAULT 0,
            human_turns INTEGER NOT NULL DEFAULT 0,
            user_words INTEGER NOT NULL DEFAULT 0,
            assistant_words INTEGER NOT NULL DEFAULT 0,
            expletive_count INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE turns (
            id INTEGER PRIMARY KEY,
            session_id TEXT NOT NULL,
            seq INTEGER NOT NULL,
            role TEXT NOT NULL,
            origin TEXT NOT NULL,
            is_human INTEGER NOT NULL,
            timestamp TEXT,
            hour_ct INTEGER,
            month TEXT,
            repo TEXT NOT NULL,
            runtime TEXT NOT NULL,
            is_subagent INTEGER NOT NULL,
            expletives TEXT NOT NULL,
            text TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE turns_fts USING fts5(
            text,
            content='turns',
            content_rowid='id',
            tokenize='porter unicode61 remove_diacritics 2'
        );

        CREATE VIRTUAL TABLE sessions_fts USING fts5(
            title,
            repo,
            content='sessions',
            content_rowid='rowid',
            tokenize='porter unicode61 remove_diacritics 2'
        );
        """
    )

    # Stats accumulators
    seen_human_dedup: set[tuple[str, str, str, str, int]] = set()
    replies: dict[tuple[str, str, str, str, int], tuple[str, int, int]] = {}
    sess_turns: Counter[str] = Counter()
    sess_human_turns: Counter[str] = Counter()
    sess_user_words: Counter[str] = Counter()
    sess_asst_words: Counter[str] = Counter()
    sess_exp_count: Counter[str] = Counter()
    sess_first_line: dict[str, str] = {}

    total_dialogue_turns = 0
    total_human_turns = 0
    human_words: Counter[str] = Counter()
    assistant_words: Counter[str] = Counter()
    subagent_words: Counter[str] = Counter()
    hour_turns = [0] * 24
    hour_exp = [0] * 24
    exp_family_counts: Counter[str] = Counter()
    exp_exact_counts: Counter[str] = Counter()
    exp_sessions: set[str] = set()
    praise_damn = 0
    polite_total = 0
    month_turns: Counter[str] = Counter()
    sample_quotes: dict[str, list[dict]] = defaultdict(list)

    # Stream turns in order and write directly to dst.
    turn_batch: list[tuple] = []
    next_turn_id = 0

    def flush_turns() -> None:
        if not turn_batch:
            return
        dst.executemany(
            """
            INSERT INTO turns (
                id, session_id, seq, role, origin, is_human, timestamp,
                hour_ct, month, repo, runtime, is_subagent, expletives, text
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            turn_batch,
        )
        turn_batch.clear()

    cur = src.execute(
        """
        SELECT session_key, seq, role, origin, timestamp, text
        FROM turns
        WHERE origin != 'tool'
        ORDER BY session_key, seq
        """
    )
    for row, raw_text in dialogue_rows(cur, selected, policy):
        sk = row["session_key"]
        repo, srow = selected[sk]
        runtime = srow["runtime"]
        is_sub = int(srow["is_subagent"])
        role = row["role"]
        origin = row["origin"]
        if sk in automated and role == "user" and origin in ("human", "attachment"):
            origin = "agent_brief"
        ts = row["timestamp"] or srow["started_at"] or ""
        when = central(ts)
        day = when.date().isoformat() if when else ""
        month = day[:7]
        if not raw_text.strip():
            continue

        next_turn_id += 1
        total_dialogue_turns += 1
        sess_turns[sk] += 1
        # A helper's own first words report back. Only what it was asked can name it.
        if sk not in sess_first_line and (role == "user" or not is_sub):
            first_line = plain_name(" ".join(human_prose(raw_text).split()), 96)
            if first_line:
                sess_first_line[sk] = first_line

        # A forked session starts with a copy of the turns before the fork.
        dk = (repo, ts[:19], origin, raw_text[:120], len(raw_text))
        words_len = len(raw_text.split())
        if role == "assistant":
            sess_asst_words[sk] += words_len
            # A copy in a subagent's history is still a main reply, in either scan order.
            if origin == "assistant" and (dk not in replies or not is_sub):
                replies[dk] = (day, word_count(raw_text), is_sub)
        else:
            sess_user_words[sk] += words_len

        hour_ct = when.hour if when else None
        is_human = 0
        exp_tags_str = ""

        if role == "user" and not is_sub and human_input(origin, srow["cwd"]):
            if dk not in seen_human_dedup:
                seen_human_dedup.add(dk)
                is_human = 1
                total_human_turns += 1
                if month:
                    month_turns[month] += 1
                sess_human_turns[sk] += 1

                prose = FENCED_CODE.sub(" ", raw_text)
                human_words[day] += word_count(human_prose(raw_text))
                if hour_ct is not None:
                    hour_turns[hour_ct] += 1

                polite_total += len(POLITE_RE.findall(prose))

                hits = find_expletives(raw_text)
                if hits:
                    fams_in_turn = sorted({h[0] for h in hits})
                    exp_tags_str = "," + ",".join(fams_in_turn) + ","
                    sess_exp_count[sk] += len(hits)
                    exp_sessions.add(sk)
                    for fam, exact, st, en in hits:
                        exp_family_counts[fam] += 1
                        exp_exact_counts[exact] += 1
                        if hour_ct is not None:
                            hour_exp[hour_ct] += 1
                        if fam == "damn":
                            ctx = prose[max(0, st - 20) : en + 30]
                            if PRAISE_DAMN_RE.search(ctx):
                                praise_damn += 1
                    # Keep concise, clean real quotes per family for the Swear Jar card
                    first_fam, first_exact, st, en = hits[0]
                    if 16 <= len(prose.strip()) <= 260 and len(sample_quotes[first_fam]) < 5:
                        q_entry = {
                            "session_id": sk,
                            "seq": int(row["seq"]),
                            "repo": repo,
                            "runtime": runtime,
                            "date": f"{when:%Y-%m-%d}" if when else "",
                            "family": first_fam,
                            "word": first_exact,
                            "text": build_snippet(raw_text, st, en, radius=70),
                        }
                        sample_quotes[first_fam].append(q_entry)
                        if len(sample_quotes["all"]) < 8:
                            sample_quotes["all"].append(q_entry)

        turn_batch.append(
            (
                next_turn_id,
                sk,
                int(row["seq"]),
                role,
                origin,
                is_human,
                ts,
                hour_ct,
                month,
                repo,
                runtime,
                is_sub,
                exp_tags_str,
                raw_text,
            )
        )
        if len(turn_batch) >= 5000:
            flush_turns()

    flush_turns()

    for day, words, is_sub in replies.values():
        assistant_words[day] += words
        if is_sub:
            subagent_words[day] += words
        elif day:
            month_turns[day[:7]] += 1
    del replies

    # Insert sessions (only those that exist in selected; resolve parent_id to full session_key when public).
    main_sessions_count = 0
    subagent_sessions_count = 0

    sess_rows_out = []
    for sk, (repo, srow) in selected.items():
        if sess_turns[sk] == 0:
            continue
        rt = srow["runtime"]
        is_sub = int(srow["is_subagent"])
        started = srow["started_at"] or ""
        ended = srow["ended_at"] or started
        began = central(started)
        month = f"{began:%Y-%m}" if began else ""
        parent_key = None
        if srow["parent_id"]:
            cand = f"{rt}:{srow['parent_id']}"
            if cand in selected and sess_turns[cand]:
                parent_key = cand

        raw_title = plain_name(clean(sk, conversation_text(srow["title"] or "", "title", rt)))
        if not raw_title or NO_NAME_RE.match(raw_title):
            if sk in sess_first_line:
                raw_title = sess_first_line[sk]
            else:
                parent_title = ""
                if parent_key and parent_key in selected:
                    pt = plain_name(clean(parent_key, conversation_text(selected[parent_key][1]["title"] or "", "title", rt)))
                    if pt and not NO_NAME_RE.match(pt):
                        parent_title = pt
                if parent_title and is_sub:
                    raw_title = f"{parent_title} (subagent)"
                else:
                    raw_title = f"{repo} ({began.date() if began else rt})"

        sess_rows_out.append(
            (
                sk,
                rt,
                repo,
                is_sub,
                parent_key,
                raw_title,
                clean(sk, srow["model"] or ""),
                started,
                ended,
                month,
                sess_turns[sk],
                sess_human_turns[sk],
                sess_user_words[sk],
                sess_asst_words[sk],
                sess_exp_count[sk],
            )
        )
        if is_sub == 0:
            main_sessions_count += 1
        else:
            subagent_sessions_count += 1

    dst.executemany(
        """
        INSERT INTO sessions (
            id, runtime, repo, is_subagent, parent_id, title, model,
            started_at, ended_at, month, turn_count, human_turns,
            user_words, assistant_words, expletive_count
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        sess_rows_out,
    )

    # Only the screened, published question can authorize its recording.
    dst.execute("CREATE INDEX idx_turns_session_seq ON turns(session_id, seq)")
    recordings.select(dst)
    # Populate FTS5 indexes & secondary indexes.
    dst.executescript(
        """
        INSERT INTO turns_fts(turns_fts) VALUES('rebuild');
        INSERT INTO sessions_fts(sessions_fts) VALUES('rebuild');

        CREATE INDEX idx_sessions_started ON sessions(started_at DESC);
        CREATE INDEX idx_sessions_repo_started ON sessions(repo, started_at DESC);
        CREATE INDEX idx_sessions_month ON sessions(month);
        CREATE INDEX idx_sessions_runtime ON sessions(runtime);
        CREATE INDEX idx_sessions_parent ON sessions(parent_id);
        CREATE INDEX idx_sessions_expletives ON sessions(expletive_count DESC);

        CREATE INDEX idx_turns_human_ts ON turns(is_human, timestamp DESC);
        CREATE INDEX idx_turns_repo_ts ON turns(repo, timestamp DESC);
        CREATE INDEX idx_turns_hour ON turns(hour_ct);
        CREATE INDEX idx_turns_month ON turns(month);
        """
    )

    # Verify zero forbidden secrets or private paths slipped into the DB.
    for where, txt in dst.execute(
        "SELECT 'turn ' || id, text FROM turns UNION ALL SELECT 'the name of ' || id, title FROM sessions"
    ):
        for label, pat in VERIFY_FORBIDDEN:
            if pat.search(txt):
                dst.close()
                src.close()
                tmp_db.unlink(missing_ok=True)
                raise RuntimeError(f"Privacy/secret check failed ({label}) on {where}")

    cases = knew.count(dst)
    titles = {row[0]: row[5] for row in sess_rows_out}

    # An undated turn still counts in the overall figure, never in an invented day.
    total_human_words = sum(human_words.values())
    total_asst_words = sum(assistant_words.values())
    total_exp = sum(exp_family_counts.values())
    # Peak swear rate hour (among hours with >= 100 human turns so tiny hours don't skew)
    peak_exp_hour = 1
    peak_exp_rate = 0.0
    for h in range(24):
        if hour_turns[h] >= 100:
            rate = (hour_exp[h] / hour_turns[h]) * 100.0
            if rate > peak_exp_rate:
                peak_exp_rate = rate
                peak_exp_hour = h

    peak_turn_hour = max(range(24), key=lambda h: hour_turns[h])
    night_turns = sum(hour_turns[h] for h in (21, 22, 23, 0, 1, 2))
    night_pct = round(night_turns / max(1, sum(hour_turns)) * 100.0, 1)

    families_out = []
    for key, label, color in FAMILY_ORDER:
        cnt = exp_family_counts[key]
        # Build concise detail breakdown of exact words in this family
        words_in_fam = [(w, c) for w, c in exp_exact_counts.most_common() if family_of(w) == key]
        detail = " · ".join(f"{c} {w}" for w, c in words_in_fam[:3])
        families_out.append({"key": key, "label": label, "color": color, "count": cnt, "detail": detail})

    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    stats = {
        "schema_version": SCHEMA_VERSION,
        "built_at": built_at,
        "totals": {
            "sessions": len(sess_rows_out),
            "main_sessions": main_sessions_count,
            "subagents": subagent_sessions_count,
            "turns": total_dialogue_turns,
            "human_turns": total_human_turns,
            "human_words": total_human_words,
            "assistant_words": total_asst_words,
            "subagent_words": sum(subagent_words.values()),
            "ratio": round(total_asst_words / total_human_words, 1) if total_human_words else None,
        },
        "words_by_day": [
            {
                "date": day,
                "human_words": human_words[day],
                "assistant_words": assistant_words[day],
                "subagent_words": subagent_words[day],
            }
            for day in sorted(human_words.keys() | assistant_words.keys()) if day
        ],
        "expletives": {
            "total": total_exp,
            "sessions": len(exp_sessions),
            "per_1k_words": round(total_exp / max(1, total_human_words) * 1000.0, 2),
            "polite_total": polite_total,
            "polite_ratio": round(polite_total / max(1, total_exp), 1),
            "praise_damn": praise_damn,
            "peak_hour_ct": peak_exp_hour,
            "peak_hour_rate": round(peak_exp_rate, 1),
            "families": families_out,
            "sample_quotes": dict(sample_quotes),
        },
        "by_hour": [
            {"hour": h, "turns": hour_turns[h], "expletives": hour_exp[h]}
            for h in range(24)
        ],
        "peak_turn_hour": peak_turn_hour,
        "night_pct": night_pct,
    }
    if cases is not None and month_turns:
        stats["pretends"] = {
            "months": [
                {"month": m, "label": MONTH_NAMES[int(m[5:]) - 1], "turns": month_turns[m]}
                for m in month_range(min(month_turns), max(month_turns))
            ],
            "cases": [{**c, "title": titles[c["session_id"]]} for c in cases],
        }

    stats_json = json.dumps(stats, separators=(",", ":"), ensure_ascii=False)
    dst.executemany(
        "INSERT OR REPLACE INTO meta (k, v) VALUES (?, ?)",
        [
            ("schema_version", SCHEMA_VERSION),
            ("built_at", built_at),
            ("stats_json", stats_json),
        ],
    )
    dst.commit()
    dst.execute("VACUUM")
    dst.close()
    src.close()

    tmp_db.replace(out_db)
    if stats_out is not None:
        stats_out.parent.mkdir(parents=True, exist_ok=True)
        stats_out.write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n")

    return stats


def dialogue_hash(db_path: Path) -> str:
    """A redaction can change while counts, word lengths and names all stay the same."""
    digest = hashlib.sha256()
    with closing(sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)) as db:
        for table in ("sessions", "turns"):
            for row in db.execute(f"SELECT * FROM {table} ORDER BY id"):
                digest.update(json.dumps(row, ensure_ascii=False).encode())
    return digest.hexdigest()


def names_hash(db_path: Path) -> str:
    with closing(sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)) as db:
        names = db.execute("SELECT id, title FROM sessions ORDER BY id").fetchall()
    return hashlib.sha256(json.dumps(names).encode()).hexdigest()


def compress_zstd(db_path: Path, zst_path: Path, level: int = 10) -> tuple[str, int, int]:
    zstd_bin = shutil.which("zstd")
    if not zstd_bin:
        raise RuntimeError("zstd binary not found on PATH (brew install zstd)")
    tmp_zst = zst_path.with_suffix(".zst.tmp")
    tmp_zst.unlink(missing_ok=True)
    subprocess.run(
        [zstd_bin, f"-{level}", "-q", "-f", str(db_path), "-o", str(tmp_zst)],
        check=True,
    )
    # SHA-256 of the compressed payload (what door verifies on download)
    h = hashlib.sha256()
    with tmp_zst.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    tmp_zst.replace(zst_path)
    return h.hexdigest(), db_path.stat().st_size, zst_path.stat().st_size


# --- Pure-stdlib Cloudflare R2 S3 SigV4 uploader (mirrors door-store credentials) ---

def _cf_token_id(account_id: str, token: str) -> str:
    for url in (
        f"{CLOUDFLARE_API}/accounts/{account_id}/tokens/verify",
        f"{CLOUDFLARE_API}/user/tokens/verify",
    ):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if data.get("success") and data.get("result", {}).get("id"):
                    return str(data["result"]["id"])
        except urllib.error.HTTPError:
            continue
    raise RuntimeError("Cloudflare rejected DOOR_R2_TOKEN when resolving token id")


def _sign_v4(key: bytes, msg: str) -> bytes:
    return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()


def _r2_request(
    method: str,
    account_id: str,
    bucket: str,
    object_key: str,
    access_key: str,
    secret_key: str,
    body: bytes = b"",
    content_type: str | None = None,
) -> tuple[int, bytes]:
    host = f"{account_id}.r2.cloudflarestorage.com"
    canonical_uri = "/" + urllib.parse.quote(f"{bucket}/{object_key}", safe="/-_.~")
    now = datetime.now(timezone.utc)
    amz_date = now.strftime("%Y%m%dT%H%M%SZ")
    date_stamp = now.strftime("%Y%m%d")
    payload_hash = hashlib.sha256(body).hexdigest()

    headers = {
        "host": host,
        "x-amz-content-sha256": payload_hash,
        "x-amz-date": amz_date,
    }
    if content_type:
        headers["content-type"] = content_type

    signed_names = sorted(headers.keys())
    canonical_headers = "".join(f"{k}:{headers[k]}\n" for k in signed_names)
    signed_headers = ";".join(signed_names)
    canonical_request = "\n".join([method, canonical_uri, "", canonical_headers, signed_headers, payload_hash])

    scope = f"{date_stamp}/auto/s3/aws4_request"
    string_to_sign = "\n".join(
        [
            "AWS4-HMAC-SHA256",
            amz_date,
            scope,
            hashlib.sha256(canonical_request.encode("utf-8")).hexdigest(),
        ]
    )
    k_date = _sign_v4(("AWS4" + secret_key).encode("utf-8"), date_stamp)
    k_region = _sign_v4(k_date, "auto")
    k_service = _sign_v4(k_region, "s3")
    k_signing = _sign_v4(k_service, "aws4_request")
    signature = hmac.new(k_signing, string_to_sign.encode("utf-8"), hashlib.sha256).hexdigest()

    auth = f"AWS4-HMAC-SHA256 Credential={access_key}/{scope}, SignedHeaders={signed_headers}, Signature={signature}"
    req_headers = {
        "Authorization": auth,
        "x-amz-date": amz_date,
        "x-amz-content-sha256": payload_hash,
    }
    if content_type:
        req_headers["Content-Type"] = content_type

    url = f"https://{host}{canonical_uri}"
    # The socket timeout applies to one sendall. Bound each write so a
    # healthy slow connection can take more than five minutes in total.
    data = None
    if method == "PUT":
        req_headers["Content-Length"] = str(len(body))
        block_size = 64 * 1024
        data = (body[i:i + block_size] for i in range(0, len(body), block_size))
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def upload_to_r2(zst_path: Path, manifest: dict, prefix: str = R2_PREFIX, only_if_changed: bool = False,
                 audio: tuple[str, ...] = ()) -> bool:
    token = os.environ.get("DOOR_R2_TOKEN", "").strip()
    if not token:
        raise RuntimeError("DOOR_R2_TOKEN is not set (run via `lockbox run -e door-r2 -- ...`)")
    access_key = _cf_token_id(R2_ACCOUNT_ID, token)
    secret_key = hashlib.sha256(token.encode("utf-8")).hexdigest()

    manifest_key = f"{prefix}/manifest.json"
    db_key = f"{prefix}/latest.db.zst"

    if only_if_changed:
        code, raw = _r2_request("GET", R2_ACCOUNT_ID, R2_BUCKET, manifest_key, access_key, secret_key)
        if code == 200:
            try:
                remote = json.loads(raw.decode("utf-8"))
                fields = ("sessions", "turns", "pretends", "schema_version", "word_history_sha256", "names_sha256", "dialogue_sha256")
                if all(remote.get(k) == manifest.get(k) for k in fields):
                    print("Remote R2 manifest already has identical counts; skipping upload.")
                    return False
            except Exception:
                pass

    # Upload the recordings before exposing their links. A failed run can
    # resume with only the missing objects on the next ordinary publication.
    for name in audio:
        key = f"{prefix}/audio/{name}"
        code, _ = _r2_request("HEAD", R2_ACCOUNT_ID, R2_BUCKET, key, access_key, secret_key)
        if code == 404:
            code, _ = _r2_request("PUT", R2_ACCOUNT_ID, R2_BUCKET, key, access_key, secret_key,
                                  body=recordings.read(name), content_type="audio/mp4")
        if code not in (200, 201):
            raise RuntimeError(f"Recording upload failed: HTTP {code}")
    db_bytes = zst_path.read_bytes()
    code, err = _r2_request(
        "PUT",
        R2_ACCOUNT_ID,
        R2_BUCKET,
        db_key,
        access_key,
        secret_key,
        body=db_bytes,
        content_type="application/zstd",
    )
    if code not in (200, 201):
        raise RuntimeError(f"R2 PUT {db_key} failed: HTTP {code} {err[:200]!r}")

    manifest_bytes = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    code, err = _r2_request(
        "PUT",
        R2_ACCOUNT_ID,
        R2_BUCKET,
        manifest_key,
        access_key,
        secret_key,
        body=manifest_bytes,
        content_type="application/json",
    )
    if code not in (200, 201):
        raise RuntimeError(f"R2 PUT {manifest_key} failed: HTTP {code} {err[:200]!r}")

    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index-db", type=Path, default=DEFAULT_INDEX_DB)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--stats-out", type=Path, default=DEFAULT_STATS_PATH)
    parser.add_argument("--no-stats-out", action="store_true", help="Do not touch site/transcripts/stats.json")
    parser.add_argument("--no-gh", action="store_true", help="Skip `gh repo list` discovery")
    parser.add_argument("--personal", type=Path, help="Local publication choices for all conversations")
    parser.add_argument("--refresh-index", action="store_true", help="Run `transcript-index update` first")
    parser.add_argument("--upload", action="store_true", help="Upload compressed DB and manifest to Cloudflare R2")
    parser.add_argument("--only-if-changed", action="store_true", help="Skip R2 upload when counts match remote manifest")
    parser.add_argument("--zstd-level", type=int, default=10)
    args = parser.parse_args()

    if args.upload:
        # A slow manual publication can overlap the scheduled job. Take the
        # lock before building, so the waiting publisher uses a fresh snapshot.
        DEFAULT_OUT_DIR.mkdir(parents=True, exist_ok=True)
        with (DEFAULT_OUT_DIR / "publish.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            publish(args)
    else:
        publish(args)


def publish(args: argparse.Namespace) -> None:
    ensure_local_index_fresh(args.refresh_index)

    db_path = args.out_dir / "transcripts.sqlite3"
    zst_path = args.out_dir / "latest.db.zst"
    manifest_path = args.out_dir / "manifest.json"

    stats = build_archive(
        index_db=args.index_db,
        out_db=db_path,
        stats_out=None if args.no_stats_out else args.stats_out,
        use_gh=not args.no_gh,
        publication=Publication(args.personal),
    )
    sha256_zst, raw_bytes, zst_bytes = compress_zstd(db_path, zst_path, level=args.zstd_level)
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "built_at": stats["built_at"],
        "sha256": sha256_zst,
        "db_bytes": raw_bytes,
        "compressed_bytes": zst_bytes,
        "sessions": stats["totals"]["sessions"],
        "turns": stats["totals"]["turns"],
        # A corrected attribution or date can change the chart without adding a turn.
        "word_history_sha256": hashlib.sha256(json.dumps(stats["words_by_day"]).encode()).hexdigest(),
        # So can a better name.
        "names_sha256": names_hash(db_path),
        "dialogue_sha256": dialogue_hash(db_path),
        "pretends": len(stats["pretends"]["cases"]) if "pretends" in stats else None,
        "object": f"{R2_PREFIX}/latest.db.zst",
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    print(
        f"Built {db_path} ({raw_bytes/1048576:.1f} MiB -> {zst_bytes/1048576:.1f} MiB zst, sha={sha256_zst[:12]}) | "
        f"{stats['totals']['sessions']:,} sessions ({stats['totals']['main_sessions']:,} main, "
        f"{stats['totals']['subagents']:,} subagents), {stats['totals']['turns']:,} turns, "
        f"{stats['expletives']['total']} expletives, {manifest['pretends']} pretends"
    )

    if args.upload:
        uploaded = upload_to_r2(zst_path, manifest, only_if_changed=args.only_if_changed,
                                audio=tuple(recordings.listed(db_path)))
        if uploaded:
            print(f"Uploaded to R2 bucket {R2_BUCKET}/{R2_PREFIX}/ (sha={sha256_zst[:12]})")


if __name__ == "__main__":
    main()
