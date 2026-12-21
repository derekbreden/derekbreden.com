#!/usr/bin/env python3
"""Build site/arrivals/ on derekbreden.com from active Cold Arrivals confirmed across repos.

Pure standard library Python 3.9+.

Modes:
  python3 arrivals/build.py               # Scan sibling checkouts under ~/Developer
  python3 arrivals/build.py --check       # Verify site/arrivals/ matches active repos without writing
  python3 arrivals/build.py --github      # Discover & confirm from public GitHub derekbreden/* repos
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

SITE_ORIGIN = "https://derekbreden.com"
GITHUB_OWNER = "derekbreden"
MANIFEST_REL = Path(".agents/arrivals.json")
PRIVATE_REPO_NAMES = frozenset({"biography"})
SKIP_BUNDLE_NAMES = frozenset({".DS_Store", "spec.json", "arrival.json"})
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

CHANNELS: dict[str, dict[str, str]] = {
    "google-search": {
        "name": "Google Search & Paid Ad",
        "sequence": "Search query → Sponsored ad or organic result among rivals → Live landing & first input",
    },
    "app-store": {
        "name": "Apple App Store Search",
        "sequence": "App Store query → Listing + 3 screenshots among rivals → Get → Open → Launch splash → Welcome & first tap",
    },
    "play-store": {
        "name": "Google Play Store Search",
        "sequence": "Play Store query → Listing among rivals → Install → Open → Launch splash → Welcome & first tap",
    },
    "text-invite": {
        "name": "Text / Group Chat Invite",
        "sequence": "Incoming text message + link preview bubble → Tap link → Live room or shared page",
    },
    "email-inbox": {
        "name": "Email Inbox",
        "sequence": "Inbox row beside ordinary mail → Open message → Click primary link → Landing screen",
    },
    "desktop-download": {
        "name": "Desktop Web Download & Install",
        "sequence": "Website download click → OS download / DMG / installer prompt → First app launch window",
    },
    "qr-scan": {
        "name": "Physical or Screen QR Scan",
        "sequence": "Camera QR banner → Tap notification → Live room or join flow",
    },
}

FORBIDDEN_SPOILER_PATTERNS = (
    re.compile(r"\bcold[\s_-]?arrival\s+(test|eval|rubric|harness)\b", re.I),
    re.compile(r"\bclick here to test our\b", re.I),
    re.compile(r"\bfor blind (agent|reader|evaluator)\b", re.I),
    re.compile(r"\btest fixture\b", re.I),
)


class _RelRefParser(HTMLParser):
    """Extract relative src/href/data-src attributes from HTML."""

    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for k, v in attrs:
            if k in ("src", "href", "data-src") and v:
                self.refs.append(v.strip())


def _esc(val: Any) -> str:
    return html.escape(str(val or ""), quote=True)


def _run_git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _github_url_from_remote(repo: Path) -> str:
    proc = _run_git(repo, "remote", "get-url", "origin")
    raw = proc.stdout.strip()
    if not raw:
        return f"https://github.com/{GITHUB_OWNER}/{repo.name}"
    if raw.startswith("git@github.com:"):
        path = raw[len("git@github.com:") :]
        if path.endswith(".git"):
            path = path[:-4]
        return f"https://github.com/{path}"
    if raw.startswith(("https://github.com/", "http://github.com/")):
        return raw[:-4] if raw.endswith(".git") else raw
    return f"https://github.com/{GITHUB_OWNER}/{repo.name}"


def _tracked_files_under(repo: Path, rel_root: Path) -> list[Path]:
    proc = _run_git(repo, "ls-files", "-z", "--", rel_root.as_posix())
    if proc.returncode != 0:
        raise ValueError(f"{repo.name}: git ls-files failed for {rel_root}: {proc.stderr.strip()}")
    files: list[Path] = []
    for raw in proc.stdout.split("\0"):
        if not raw:
            continue
        p = (repo / raw).resolve()
        if p.is_file():
            files.append(p)
    return sorted(files)


def _latest_commit_for(repo: Path, rel_root: Path) -> tuple[str, str, str]:
    proc = _run_git(repo, "log", "-1", "--format=%H%n%h%n%cI", "--", rel_root.as_posix())
    lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
    if proc.returncode != 0 or len(lines) < 3:
        head = _run_git(repo, "log", "-1", "--format=%H%n%h%n%cI")
        lines = [ln.strip() for ln in head.stdout.splitlines() if ln.strip()]
    if len(lines) < 3:
        return ("", "", "")
    return (lines[0], lines[1], lines[2])


def _bundle_digest(files: list[Path], root_dir: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    total_bytes = 0
    for f in sorted(files):
        rel = f.relative_to(root_dir).as_posix()
        data = f.read_bytes()
        total_bytes += len(data)
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(data)
        h.update(b"\0")
    return h.hexdigest(), total_bytes


def _check_relative_refs(html_files: list[Path], root_dir: Path) -> list[str]:
    errors: list[str] = []
    resolved_root = root_dir.resolve()
    for hf in html_files:
        parser = _RelRefParser()
        try:
            parser.feed(hf.read_text(encoding="utf-8", errors="replace"))
        except Exception as exc:
            errors.append(f"{hf.relative_to(root_dir)}: HTML parse error ({exc})")
            continue
        for ref in parser.refs:
            if not ref or ref.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "javascript:", "blob:")):
                continue
            clean = ref.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            if clean.startswith("/"):
                errors.append(f"{hf.relative_to(root_dir)}: root-relative ref '{ref}' will not resolve inside standalone bundle")
                continue
            target = (hf.parent / clean).resolve()
            if not target.is_relative_to(resolved_root):
                errors.append(f"{hf.relative_to(root_dir)}: ref '{ref}' escapes arrival root")
                continue
            if not target.exists():
                errors.append(f"{hf.relative_to(root_dir)}: missing local ref '{ref}'")
    return errors


def _check_spoilers(entry_file: Path) -> list[str]:
    txt = entry_file.read_text(encoding="utf-8", errors="replace")
    found = []
    for pat in FORBIDDEN_SPOILER_PATTERNS:
        m = pat.search(txt)
        if m:
            found.append(m.group(0))
    return found


def confirm_repo_arrivals(
    repo: Path,
    *,
    harness_arrivals_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Read and actively confirm every declared Cold Arrival in a repository."""
    manifest = repo / MANIFEST_REL
    if not manifest.is_file():
        return []
    if repo.name in PRIVATE_REPO_NAMES:
        raise ValueError(f"refusing to publish from private repository '{repo.name}'")

    try:
        raw = json.loads(manifest.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ValueError(f"{repo.name}: invalid JSON in {MANIFEST_REL} ({exc})") from exc
    items = raw.get("arrivals") if isinstance(raw, dict) else None
    if not isinstance(items, list):
        raise ValueError(f"{repo.name}: {MANIFEST_REL} must contain an 'arrivals' list")

    gh_url = _github_url_from_remote(repo)
    confirmed: list[dict[str, Any]] = []

    for idx, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"{repo.name}: arrivals[{idx}] must be an object")
        slug = str(item.get("slug") or "").strip()
        if not SLUG_RE.fullmatch(slug):
            raise ValueError(f"{repo.name}: invalid slug '{slug}'")
        if item.get("public_safe") is not True:
            raise ValueError(f"{repo.name}/{slug}: public_safe must be true to publish on derekbreden.com")
        channel = str(item.get("channel") or "").strip()
        if channel not in CHANNELS:
            raise ValueError(f"{repo.name}/{slug}: unknown channel '{channel}'")
        title = str(item.get("title") or "").strip()
        trigger = str(item.get("trigger") or "").strip()
        summary = str(item.get("summary") or "").strip()
        device = str(item.get("device") or "phone").strip().lower()
        root_rel = Path(str(item.get("root") or "").strip())
        entry_rel = str(item.get("entry") or "index.html").strip()
        if not title or not trigger or not root_rel.as_posix() or root_rel.is_absolute():
            raise ValueError(f"{repo.name}/{slug}: title, trigger, and relative root are required")

        root_dir = (repo / root_rel).resolve()
        if not root_dir.is_relative_to(repo.resolve()) or not root_dir.is_dir():
            raise ValueError(f"{repo.name}/{slug}: arrival root does not exist ({root_rel})")

        entry_file = (root_dir / entry_rel).resolve()
        if not entry_file.is_relative_to(root_dir) or not entry_file.is_file():
            raise ValueError(f"{repo.name}/{slug}: entry file missing ({root_rel / entry_rel})")

        # Confirm entry is Git-tracked (active in repo, not untracked scratch)
        tracked_check = _run_git(repo, "ls-files", "--error-unmatch", "--", (root_rel / entry_rel).as_posix())
        if tracked_check.returncode != 0:
            raise ValueError(f"{repo.name}/{slug}: entry '{root_rel / entry_rel}' is not Git-tracked (not confirmed active)")

        tracked_files = [
            f for f in _tracked_files_under(repo, root_rel)
            if f.name not in SKIP_BUNDLE_NAMES
        ]
        if entry_file not in tracked_files:
            raise ValueError(f"{repo.name}/{slug}: entry file missing from tracked bundle files")

        # Validate relative refs across every tracked HTML in the bundle
        html_files = [f for f in tracked_files if f.suffix.lower() in (".html", ".htm")]
        ref_errors = _check_relative_refs(html_files, root_dir)
        if ref_errors:
            raise ValueError(f"{repo.name}/{slug}: broken relative asset(s): {'; '.join(ref_errors)}")

        # Validate zero spoilers in entry HTML
        spoilers = _check_spoilers(entry_file)
        if spoilers:
            raise ValueError(f"{repo.name}/{slug}: spoiler text detected in {entry_rel}: {', '.join(spoilers)}")

        full_sha, short_sha, committed_at = _latest_commit_for(repo, root_rel)
        digest, total_bytes = _bundle_digest(tracked_files, root_dir)

        # Optional rich catches, lessons, and step previews from harness/craft/cold-arrival/arrivals/<slug>/
        harness_meta: dict[str, Any] = {}
        harness_dir: Path | None = None
        if harness_arrivals_dir is not None:
            cand = harness_arrivals_dir / slug
            if (cand / "arrival.json").is_file():
                try:
                    harness_meta = json.loads((cand / "arrival.json").read_text(encoding="utf-8"))
                    harness_dir = cand
                except ValueError:
                    harness_meta = {}

        also_links = []
        for al in item.get("also") or []:
            if isinstance(al, dict) and al.get("label") and al.get("href"):
                al_target = (root_dir / str(al["href"])).resolve()
                if not al_target.is_relative_to(root_dir) or not al_target.is_file():
                    raise ValueError(f"{repo.name}/{slug}: also link target missing ({al['href']})")
                also_links.append({"label": str(al["label"]), "href": str(al["href"])})

        steps_meta: list[dict[str, Any]] = []
        if isinstance(harness_meta.get("steps"), list) and harness_meta["steps"]:
            for s in harness_meta["steps"]:
                step_entry = {"label": str(s.get("label") or ""), "note": str(s.get("note") or "")}
                if s.get("image") and harness_dir and (harness_dir / str(s["image"])).is_file():
                    step_entry["_src_image"] = str((harness_dir / str(s["image"])).resolve())
                    step_entry["image_name"] = Path(str(s["image"])).name
                steps_meta.append(step_entry)
        else:
            for label in item.get("steps") or []:
                steps_meta.append({"label": str(label), "note": ""})

        confirmed.append(
            {
                "slug": slug,
                "title": title,
                "channel": channel,
                "channel_name": CHANNELS[channel]["name"],
                "trigger": trigger,
                "device": device,
                "summary": summary or str(harness_meta.get("summary") or ""),
                "source_repo": repo.name,
                "source_github_url": gh_url,
                "source_root": root_rel.as_posix(),
                "source_entry": entry_rel,
                "source_tree_url": f"{gh_url}/tree/{short_sha or 'main'}/{root_rel.as_posix()}",
                "source_commit": full_sha,
                "source_commit_short": short_sha,
                "source_committed_at": committed_at,
                "bundle_sha256": digest,
                "bundle_files": len(tracked_files),
                "bundle_bytes": total_bytes,
                "live_path": f"{slug}/",
                "live_entry": f"{slug}/{entry_rel}",
                "live_url": f"{SITE_ORIGIN}/arrivals/{slug}/",
                "blind_url": f"{SITE_ORIGIN}/arrivals/{slug}/?blind=1",
                "also": also_links,
                "steps": steps_meta,
                "catches": harness_meta.get("catches") or [],
                "lessons": harness_meta.get("lessons") or [],
                "_root_dir": root_dir,
                "_tracked_files": tracked_files,
            }
        )
    return confirmed


def discover_local_repos(dev_root: Path) -> tuple[list[Path], Path | None]:
    repos: list[Path] = []
    harness_arrivals: Path | None = None
    if not dev_root.is_dir():
        return repos, None
    for entry in sorted(dev_root.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        if entry.name == "harness" and (entry / "craft/cold-arrival/arrivals").is_dir():
            harness_arrivals = entry / "craft/cold-arrival/arrivals"
        if entry.name in PRIVATE_REPO_NAMES:
            continue
        if (entry / ".git").exists() and (entry / MANIFEST_REL).is_file():
            repos.append(entry)
    return repos, harness_arrivals


def _gh_api_json(url: str) -> Any:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "derekbreden-arrivals-sync"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _gh_file_exists(owner: str, repo_name: str, path: str, branch: str) -> bool:
    url = f"https://api.github.com/repos/{owner}/{repo_name}/contents/{path}?ref={branch}"
    try:
        _gh_api_json(url)
        return True
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return False
        raise


def discover_github_repos(owner: str, work_dir: Path) -> tuple[list[Path], Path | None]:
    repos_data = _gh_api_json(f"https://api.github.com/users/{owner}/repos?per_page=100&type=owner")
    cloned: list[Path] = []
    harness_arrivals: Path | None = None

    for info in sorted(repos_data, key=lambda r: r.get("name", "")):
        name = str(info.get("name") or "")
        if not name or info.get("private") or info.get("archived") or info.get("fork"):
            continue
        if name in PRIVATE_REPO_NAMES:
            continue
        branch = str(info.get("default_branch") or "main")
        need_clone = False
        is_harness = name == "harness"
        if is_harness:
            need_clone = True
        elif _gh_file_exists(owner, name, MANIFEST_REL.as_posix(), branch):
            need_clone = True
        if not need_clone:
            continue
        dst = work_dir / name
        clone_url = f"https://github.com/{owner}/{name}.git"
        proc = subprocess.run(
            ["git", "clone", "--filter=blob:none", "--branch", branch, clone_url, str(dst)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"git clone failed for {owner}/{name}: {proc.stderr.strip()}")
        if is_harness and (dst / "craft/cold-arrival/arrivals").is_dir():
            harness_arrivals = dst / "craft/cold-arrival/arrivals"
        if (dst / MANIFEST_REL).is_file():
            cloned.append(dst)
    return cloned, harness_arrivals


# ---------------------------------------------------------------------------
# Rendering site/arrivals/ (sibling craft to derekbreden.com/idioms/)
# ---------------------------------------------------------------------------


ARRIVALS_CSS = """\
@font-face {
  font-family: "Plex Sans";
  src: url(../fonts/plex-sans.woff2) format("woff2");
  font-weight: 400 700;
  font-display: swap;
}
@font-face {
  font-family: "Plex Mono";
  src: url(../fonts/plex-mono.woff2) format("woff2");
  font-weight: 400 700;
  font-display: swap;
}

:root {
  color-scheme: light dark;
  --background: #faf9f5;
  --surface: #ffffff;
  --surface-soft: #f2efe7;
  --ink: #202825;
  --muted: #545f5c;
  --accent: #b84625;
  --accent-soft: #f9eae4;
  --active: #125846;
  --active-soft: #e4f2ed;
  --line: #d1d3ca;
  --serif: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", Georgia, serif;
  --sans: "Plex Sans", system-ui, -apple-system, sans-serif;
  --mono: "Plex Mono", ui-monospace, SFMono-Regular, monospace;
  font: 16px/1.5 var(--sans);
  -webkit-font-smoothing: antialiased;
  background: var(--background);
  color: var(--ink);
}

@media (prefers-color-scheme: dark) {
  :root {
    --background: #161a19;
    --surface: #1d2220;
    --surface-soft: #222826;
    --ink: #f7f4ea;
    --muted: #bac3c0;
    --accent: #ff9870;
    --accent-soft: rgba(255, 152, 112, 0.14);
    --active: #6bd4b5;
    --active-soft: rgba(107, 212, 181, 0.14);
    --line: #3d4642;
  }
}

* { box-sizing: border-box }
body { margin: auto; max-width: 1144px; padding: 0 4vw 64px }
h1, h2, h3, p, figure { margin: 0 }
a { color: inherit; text-underline-offset: .2em }
a:hover { color: var(--accent) }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; border-radius: 4px }

.mast, footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}
.mast {
  padding: 23px 0;
  border-bottom: 1px solid var(--ink);
}
.mast h1 {
  display: flex;
  align-items: center;
  gap: 12px;
  font: bold clamp(21px, 2.8vw, 27px)/1 var(--serif);
  letter-spacing: -.04em;
}
.mast-links {
  display: flex;
  align-items: center;
  gap: 18px;
  font-size: .875rem;
  color: var(--muted);
}
.mast-links a { text-decoration: none }
.mast-links a:hover { text-decoration: underline; color: var(--accent) }

.intro {
  padding: clamp(24px, 3.8vw, 40px) 0 24px;
  border-bottom: 1px solid var(--line);
  display: grid;
  grid-template-columns: 1.45fr 1fr;
  gap: 20px 36px;
  align-items: end;
}
.intro-lead {
  font: 500 clamp(1.12rem, 2vw, 1.38rem)/1.4 var(--serif);
  letter-spacing: -.015em;
  text-wrap: pretty;
}
.intro-meta {
  font-size: .88rem;
  color: var(--muted);
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.intro-meta code {
  font-family: var(--mono);
  font-size: .82em;
  background: var(--surface-soft);
  padding: 1px 6px;
  border-radius: 5px;
  color: var(--ink);
}
.live-count {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font-weight: 600;
  color: var(--active);
}
.live-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--active);
  flex-shrink: 0;
}

.arrival {
  padding: clamp(24px, 3.5vw, 36px) 0;
  border-bottom: 1px solid var(--line);
}
.arrival-top {
  display: grid;
  grid-template-columns: minmax(280px, 380px) 1fr;
  gap: 20px clamp(20px, 3vw, 40px);
  align-items: start;
}
.strip-preview {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
  background: var(--surface-soft);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 8px;
}
.strip-preview img {
  width: 100%;
  aspect-ratio: 9 / 17.5;
  object-fit: cover;
  object-position: top center;
  border-radius: 7px;
  background: #14181a;
  display: block;
}
.strip-preview.single {
  grid-template-columns: 1fr;
}
.strip-preview.single img {
  aspect-ratio: 16 / 10;
}

.pills {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}
.pill {
  font-size: .75rem;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: 999px;
  background: var(--surface-soft);
  color: var(--muted);
  border: 1px solid var(--line);
  text-decoration: none;
}
.pill.channel {
  background: var(--accent-soft);
  color: var(--accent);
  border-color: transparent;
}
.pill.active {
  background: var(--active-soft);
  color: var(--active);
  border-color: transparent;
  font-family: var(--mono);
  font-size: .72rem;
}
.pill.active:hover { text-decoration: underline; color: var(--active) }

.arrival h2 {
  font: 500 clamp(24px, 3vw, 34px)/1.12 var(--serif);
  letter-spacing: -.035em;
  text-wrap: balance;
  margin-bottom: 10px;
}
.trigger {
  font-size: .88rem;
  color: var(--muted);
  margin-bottom: 10px;
}
.trigger code {
  font-family: var(--mono);
  font-size: .92em;
  background: var(--surface-soft);
  color: var(--ink);
  padding: 2px 8px;
  border-radius: 6px;
  font-weight: 600;
}
.summary {
  color: var(--muted);
  max-width: 58ch;
  margin-bottom: 16px;
  text-wrap: pretty;
}
.step-trail {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  font-size: .8rem;
  color: var(--muted);
  margin-bottom: 18px;
}
.step-chip {
  padding: 2px 9px;
  border-radius: 6px;
  background: var(--surface-soft);
  border: 1px solid var(--line);
  color: var(--ink);
}
.actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}
.btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 18px;
  border-radius: 999px;
  background: var(--ink);
  color: var(--background);
  text-decoration: none;
  font-weight: 600;
  font-size: .9rem;
}
.btn-primary:hover {
  background: var(--accent);
  color: #fff;
}
.btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 9px 14px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  text-decoration: none;
  font-size: .85rem;
  font-weight: 500;
}
.btn-secondary:hover {
  border-color: var(--accent);
  color: var(--accent);
}

details.evidence {
  margin-top: 18px;
  border-top: 1px dashed var(--line);
  padding-top: 12px;
}
details.evidence > summary {
  cursor: pointer;
  font-size: .88rem;
  font-weight: 600;
  color: var(--muted);
  list-style: none;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
details.evidence > summary::-webkit-details-marker { display: none }
details.evidence > summary:hover { color: var(--accent) }
details.evidence[open] > summary .chev { transform: rotate(180deg) }
.chev { transition: transform 140ms ease }

.evidence-body {
  margin-top: 16px;
  display: grid;
  grid-template-columns: 1.3fr 1fr;
  gap: 20px 28px;
}
.evidence-col h3 {
  font-size: .92rem;
  font-weight: 700;
  margin-bottom: 10px;
}
.catch-card {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 12px 14px;
  margin-bottom: 10px;
}
.catch-card strong { display: block; font-size: .9rem; margin-bottom: 4px }
.catch-card blockquote {
  margin: 6px 0 8px;
  padding: 6px 10px;
  border-left: 3px solid var(--accent);
  background: var(--surface-soft);
  font-size: .84rem;
  font-style: italic;
}
.catch-card p { font-size: .84rem; color: var(--muted); margin: 4px 0 }
.catch-card p b { color: var(--ink) }
.lessons {
  margin: 0 0 14px;
  padding-left: 18px;
  font-size: .86rem;
  color: var(--muted);
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.cmd {
  background: var(--surface-soft);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 10px 12px;
  font-size: .78rem;
}
.cmd small { display: block; color: var(--muted); margin-bottom: 4px }
.cmd code { font-family: var(--mono); overflow-wrap: anywhere; word-break: normal; color: var(--ink) }

.channels-sec {
  padding-top: 36px;
}
.channels-sec h2 {
  font: 500 clamp(22px, 2.5vw, 28px)/1.15 var(--serif);
  letter-spacing: -.03em;
  margin-bottom: 6px;
}
.channels-sec > p {
  color: var(--muted);
  font-size: .92rem;
  margin-bottom: 18px;
}
.ch-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 12px;
}
.ch-card {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 14px;
}
.ch-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 6px;
}
.ch-head code {
  font-family: var(--mono);
  font-size: .75rem;
  background: var(--surface-soft);
  padding: 2px 7px;
  border-radius: 5px;
}
.ch-state {
  font-size: .7rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--surface-soft);
  color: var(--muted);
}
.ch-state.live {
  background: var(--active-soft);
  color: var(--active);
}
.ch-card h3 { font-size: .92rem; margin-bottom: 4px }
.ch-card p { font-size: .8rem; color: var(--muted); line-height: 1.45 }

footer {
  margin-top: 44px;
  padding-top: 18px;
  border-top: 1px solid var(--line);
  font-size: .84rem;
  color: var(--muted);
}
footer a { text-decoration: none }
footer a:hover { text-decoration: underline }

@media (max-width: 860px) {
  .intro, .arrival-top, .evidence-body { grid-template-columns: 1fr }
  .strip-preview { max-width: 420px }
}
"""


def _format_short_date(iso_str: str, *, include_year: bool = True) -> str:
    if not iso_str:
        return ""
    try:
        parsed = dt.datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return parsed.strftime("%b %-d, %Y") if include_year else parsed.strftime("%b %-d")
    except ValueError:
        return iso_str[:10]


def _render_redirect_index(entry_rel: str, title: str) -> str:
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="robots" content="noindex">\n'
        '<link rel="icon" href="data:,">\n'
        f"<title>{_esc(title)}</title>\n"
        f'<meta http-equiv="refresh" content="0;url={_esc(entry_rel)}">\n'
        f"<script>location.replace({json.dumps(entry_rel)} + location.search + location.hash);</script>\n"
        "</head>\n"
        f'<body><a href="{_esc(entry_rel)}">Open {_esc(title)}</a></body>\n'
        "</html>\n"
    )


def render_site_index_html(entries: list[dict[str, Any]], *, generated_at: str) -> str:
    repo_count = len({e["source_repo"] for e in entries})
    used_channels = {e["channel"] for e in entries}

    entry_blocks: list[str] = []
    for e in entries:
        previews = e.get("preview_paths") or []
        if previews:
            # Show up to 3 representative frames (preferring threshold -> transition -> welcome/landing)
            if len(previews) <= 3:
                picked = previews
            else:
                welcome = next((p for p in previews if "welcome" in p or "landing" in p), previews[-1])
                mid = previews[len(previews) // 2]
                picked = [previews[0], mid, welcome]
                if len(set(picked)) < 3:
                    picked = [previews[0], previews[len(previews) // 2], previews[-1]]
            cls = "strip-preview single" if len(picked) == 1 else "strip-preview"
            imgs = "".join(f'<img src="{_esc(p)}" alt="" loading="lazy">' for p in picked)
            preview_html = f'<a href="{_esc(e["live_path"])}" class="{cls}" aria-label="Open {_esc(e["title"])}">{imgs}</a>'
        else:
            preview_html = f'<div class="strip-preview single"><div style="padding:28px;text-align:center;color:var(--muted)">{_esc(e["channel_name"])}</div></div>'

        steps_html = '<span aria-hidden="true">→</span>'.join(
            f'<span class="step-chip">{_esc(s["label"])}</span>' for s in (e.get("steps") or []) if s.get("label")
        )
        also_btns = "".join(
            f'<a class="btn-secondary" href="{_esc(e["slug"] + "/" + al["href"])}">{_esc(al["label"])} ↗</a>'
            for al in (e.get("also") or [])
        )
        short_date = _format_short_date(e.get("source_committed_at", ""), include_year=False)
        commit_label = f'✓ {e["source_repo"]} @ {e["source_commit_short"]}'
        if short_date:
            commit_label += f" · {short_date}"

        catches_html = []
        for c in e.get("catches") or []:
            ex = f'<blockquote>“{_esc(c["excerpt"])}”</blockquote>' if c.get("excerpt") else ""
            catches_html.append(
                f'<div class="catch-card"><strong>{_esc(c["name"])}</strong>{ex}'
                f'<p><b>What broke:</b> {_esc(c["symptom"])}</p>'
                f'<p><b>What changed:</b> {_esc(c["fix"])}</p></div>'
            )
        lessons_html = "".join(f"<li>{_esc(ls)}</li>" for ls in (e.get("lessons") or []))
        brief_cmd = (
            f'cold-arrival brief --channel {e["channel"]} '
            f'--trigger "{e["trigger"]}" '
            f'--url "{e["blind_url"]}" '
            f'--device {e["device"]} --prompt'
        )
        kb = max(1, round(e["bundle_bytes"] / 1024))
        details_label = (
            f'Documented catches ({len(e.get("catches") or [])}) &amp; blind evaluator brief'
            if e.get("catches")
            else "Blind evaluator brief &amp; bundle provenance"
        )

        entry_blocks.append(
            f'<article class="arrival" id="{_esc(e["slug"])}">'
            f'<div class="arrival-top">'
            f"{preview_html}"
            f'<div class="arrival-meta">'
            f'<div class="pills">'
            f'<span class="pill channel">{_esc(e["channel_name"])}</span>'
            f'<a class="pill active" href="{_esc(e["source_tree_url"])}" target="_blank" rel="noopener">{_esc(commit_label)}</a>'
            f'<span class="pill">{_esc(e["bundle_files"])} files · {kb} KB</span>'
            f"</div>"
            f'<h2><a href="{_esc(e["live_path"])}" style="text-decoration:none">{_esc(e["title"])}</a></h2>'
            f'<p class="trigger">External trigger: <code>{_esc(e["trigger"])}</code></p>'
            f'<p class="summary">{_esc(e["summary"])}</p>'
            f'<div class="step-trail">{steps_html}</div>'
            f'<div class="actions">'
            f'<a class="btn-primary" href="{_esc(e["live_path"])}">Walk it live ↗</a>'
            f"{also_btns}"
            f'<a class="btn-secondary" href="{_esc(e["live_path"])}?blind=1">Blind URL (?blind=1)</a>'
            f"</div>"
            f'<details class="evidence">'
            f'<summary><svg class="chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg> {details_label}</summary>'
            f'<div class="evidence-body">'
            f'<div class="evidence-col"><h3>What walking it cold caught</h3>'
            f'{("".join(catches_html) if catches_html else "<p style=color:var(--muted)>No recorded catches yet — walk it cold and add findings in harness/craft/cold-arrival.</p>")}'
            f"</div>"
            f'<div class="evidence-col">'
            f'{("<h3>What held true</h3><ul class=lessons>" + lessons_html + "</ul>" if lessons_html else "")}'
            f'<div class="cmd"><small>Hand this zero-spoiler live arrival to a blind evaluator</small><code>{_esc(brief_cmd)}</code></div>'
            f"</div></div></details>"
            f"</div></div></article>"
        )

    channel_cards = []
    for cid, meta in CHANNELS.items():
        live = cid in used_channels
        tag = '<span class="ch-state live">Active</span>' if live else '<span class="ch-state">Ready</span>'
        channel_cards.append(
            f'<div class="ch-card">'
            f'<div class="ch-head"><code>{_esc(cid)}</code>{tag}</div>'
            f'<h3>{_esc(meta["name"])}</h3>'
            f'<p>{_esc(meta["sequence"])}</p></div>'
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cold arrivals · Derek Bredensteiner</title>
<meta name="description" content="Clickable, spoiler-free external-threshold walkthroughs confirmed active across repositories — shared by human reviewers and isolated blind evaluator agents.">
<link rel="canonical" href="{SITE_ORIGIN}/arrivals/">
<link rel="alternate" href="arrivals.json" type="application/json" title="Cold arrivals">
<link rel="icon" href="../favicon.svg">
<link rel="stylesheet" href="arrivals.css">
</head>
<body>
<header class="mast">
  <h1>
    <svg width="34" height="28" viewBox="0 0 34 28" aria-hidden="true">
      <rect x="2" y="2" width="17" height="24" rx="2.5" fill="none" stroke="currentColor" stroke-width="2.4"/>
      <path d="M19 6h10v16H19" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M8 14h14m-4-4 4 4-4 4" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    Cold arrivals
  </h1>
  <nav class="mast-links" aria-label="Site navigation">
    <a href="/idioms/">Design idioms</a>
    <a href="arrivals.json">arrivals.json</a>
    <a href="/">derekbreden.com <span aria-hidden="true">↗</span></a>
  </nav>
</header>

<section class="intro">
  <p class="intro-lead">Every product starts outside its own door — in a Google search beside competitors, an App Store search hitting <em>Get → Open → Splash</em>, or a link inside a text message. Each entry below is the live, spoiler-free static build confirmed active in its repository.</p>
  <div class="intro-meta">
    <div class="live-count"><span class="live-dot" aria-hidden="true"></span>{len(entries)} confirmed active across {repo_count} public {"repository" if repo_count == 1 else "repositories"}</div>
    <div>Published from Git-tracked <code>.agents/arrivals.json</code> manifests. Retired arrivals prune automatically.</div>
  </div>
</section>

<main>
{"".join(entry_blocks)}

<section class="channels-sec">
  <h2>The seven arrival channels</h2>
  <p>One shared standard across search, app stores, chat invites, email, installers, and physical QR codes.</p>
  <div class="ch-grid">{"".join(channel_cards)}</div>
</section>
</main>

<footer>
  <span>Confirmed {_esc(_format_short_date(generated_at))} · <a href="arrivals.json">Machine-readable index (JSON)</a></span>
  <span>Built by <code>cold-arrival publish</code> · <a href="/idioms/">Design idioms</a> · <a href="/">derekbreden.com</a></span>
</footer>
</body>
</html>
"""


def _stage_into_dir(out_dir: Path, entries: list[dict[str, Any]], generated_at: str) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    previews_dir = out_dir / "previews"
    previews_dir.mkdir(parents=True, exist_ok=True)

    public_entries: list[dict[str, Any]] = []
    for e in entries:
        slug = e["slug"]
        dst_bundle = out_dir / slug
        dst_bundle.mkdir(parents=True, exist_ok=True)
        root_dir: Path = e["_root_dir"]
        for src in e["_tracked_files"]:
            rel = src.relative_to(root_dir)
            target = dst_bundle / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)
        # Ensure clean folder URL (/arrivals/<slug>/) works even when entry is search.html
        if e["source_entry"] != "index.html" and not (dst_bundle / "index.html").exists():
            (dst_bundle / "index.html").write_text(
                _render_redirect_index(e["source_entry"], e["title"]),
                encoding="utf-8",
            )

        # Copy step preview thumbnails into previews/<slug>/
        preview_paths: list[str] = []
        for s in e.get("steps") or []:
            src_img = s.get("_src_image")
            if src_img and Path(src_img).is_file():
                p_dst = previews_dir / slug / Path(src_img).name
                p_dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_img, p_dst)
                preview_paths.append(f"previews/{slug}/{p_dst.name}")

        public_entry = {
            "slug": slug,
            "title": e["title"],
            "channel": e["channel"],
            "channel_name": e["channel_name"],
            "trigger": e["trigger"],
            "device": e["device"],
            "summary": e["summary"],
            "live_url": e["live_url"],
            "blind_url": e["blind_url"],
            "live_path": e["live_path"],
            "live_entry": e["live_entry"],
            "also": e["also"],
            "steps": [{"label": s["label"], "note": s["note"]} for s in (e.get("steps") or [])],
            "preview_paths": preview_paths,
            "catches": e["catches"],
            "lessons": e["lessons"],
            "source": {
                "repo": e["source_repo"],
                "github_url": e["source_github_url"],
                "root": e["source_root"],
                "entry": e["source_entry"],
                "tree_url": e["source_tree_url"],
                "commit": e["source_commit"],
                "commit_short": e["source_commit_short"],
                "committed_at": e["source_committed_at"],
                "bundle_sha256": e["bundle_sha256"],
                "bundle_files": e["bundle_files"],
                "bundle_bytes": e["bundle_bytes"],
            },
            # Keep flat display fields for template rendering
            "source_repo": e["source_repo"],
            "source_tree_url": e["source_tree_url"],
            "source_commit_short": e["source_commit_short"],
            "source_committed_at": e["source_committed_at"],
            "bundle_files": e["bundle_files"],
            "bundle_bytes": e["bundle_bytes"],
        }
        public_entries.append(public_entry)

    # Write CSS, JSON, HTML
    (out_dir / "arrivals.css").write_text(ARRIVALS_CSS, encoding="utf-8")

    json_entries = []
    for pe in public_entries:
        je = {
            k: v
            for k, v in pe.items()
            if k not in ("source_repo", "source_tree_url", "source_commit_short", "source_committed_at", "bundle_files", "bundle_bytes")
        }
        json_entries.append(je)
    catalog = {
        "schema_version": 1,
        "site": f"{SITE_ORIGIN}/arrivals/",
        "confirmed_at": generated_at,
        "count": len(json_entries),
        "channels": CHANNELS,
        "arrivals": json_entries,
    }
    (out_dir / "arrivals.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "index.html").write_text(render_site_index_html(public_entries, generated_at=generated_at), encoding="utf-8")
    return catalog


def _dir_snapshot_hashes(root: Path, *, ignore_timestamps: bool = False) -> dict[str, str]:
    out: dict[str, str] = {}
    if not root.is_dir():
        return out
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.name == ".DS_Store":
            continue
        rel = p.relative_to(root).as_posix()
        data = p.read_bytes()
        if ignore_timestamps and rel == "arrivals.json":
            try:
                obj = json.loads(data.decode("utf-8"))
                obj.pop("confirmed_at", None)
                data = json.dumps(obj, sort_keys=True).encode("utf-8")
            except ValueError:
                pass
        out[rel] = hashlib.sha256(data).hexdigest()
    return out


def build_arrivals(
    *,
    site_arrivals_dir: Path,
    dev_root: Path | None = None,
    use_github: bool = False,
    github_owner: str = GITHUB_OWNER,
    check_only: bool = False,
) -> tuple[bool, dict[str, Any]]:
    with tempfile.TemporaryDirectory(prefix="arrivals-build-") as td:
        tmp = Path(td)
        if use_github:
            repos, harness_arrivals = discover_github_repos(github_owner, tmp / "clones")
        else:
            root = (dev_root or (Path.home() / "Developer")).expanduser().resolve()
            repos, harness_arrivals = discover_local_repos(root)

        entries: list[dict[str, Any]] = []
        seen_slugs: dict[str, str] = {}
        for repo in repos:
            for item in confirm_repo_arrivals(repo, harness_arrivals_dir=harness_arrivals):
                slug = item["slug"]
                if slug in seen_slugs:
                    raise ValueError(f"duplicate slug '{slug}' in {seen_slugs[slug]} and {repo.name}")
                seen_slugs[slug] = repo.name
                entries.append(item)

        # Deterministic newest-first ordering by source commit date then slug
        entries.sort(key=lambda e: (e.get("source_committed_at", ""), e["slug"]), reverse=True)

        # Preserve stable date when checking or when content is unchanged
        now_iso = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        staged_dir = tmp / "staged"
        catalog = _stage_into_dir(staged_dir, entries, generated_at=now_iso)

        existing_hashes = _dir_snapshot_hashes(site_arrivals_dir, ignore_timestamps=True)
        staged_hashes = _dir_snapshot_hashes(staged_dir, ignore_timestamps=True)
        changed = existing_hashes != staged_hashes

        if check_only:
            return (not changed), catalog

        if changed or not site_arrivals_dir.is_dir():
            if site_arrivals_dir.exists():
                shutil.rmtree(site_arrivals_dir)
            shutil.copytree(staged_dir, site_arrivals_dir)

        return True, catalog


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        prog="arrivals/build.py",
        description="Confirm active Cold Arrivals across repos and publish static bundles to site/arrivals/.",
    )
    parser.add_argument(
        "--dev-root",
        default=str(Path.home() / "Developer"),
        help="Root directory of local sibling git checkouts (default: ~/Developer).",
    )
    parser.add_argument(
        "--site-dir",
        default=str(repo_root / "site" / "arrivals"),
        help="Destination directory inside site/ (default: <repo>/site/arrivals).",
    )
    parser.add_argument(
        "--github",
        action="store_true",
        help="Discover and shallow-clone active public repos directly from GitHub instead of ~/Developer.",
    )
    parser.add_argument(
        "--owner",
        default=GITHUB_OWNER,
        help=f"GitHub owner to scan with --github (default: {GITHUB_OWNER}).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify site/arrivals/ matches confirmed active repos without modifying files (exit 2 on drift).",
    )
    args = parser.parse_args(argv)

    try:
        ok, catalog = build_arrivals(
            site_arrivals_dir=Path(args.site_dir).expanduser().resolve(),
            dev_root=Path(args.dev_root),
            use_github=args.github,
            github_owner=args.owner,
            check_only=args.check,
        )
    except Exception as exc:
        print(f"arrivals/build.py: ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if not ok:
            print("arrivals/build.py: DRIFT — site/arrivals/ is out of sync with active repos. Run `python3 arrivals/build.py`.", file=sys.stderr)
            return 2
        print(f"OK: {catalog['count']} active Cold Arrival(s) in sync with site/arrivals/.")
        return 0

    print(f"Published {catalog['count']} confirmed active Cold Arrival(s) -> {args.site_dir}")
    for a in catalog["arrivals"]:
        src = a["source"]
        print(f"  - {a['slug']}  [{a['channel']}]  {src['repo']}@{src['commit_short']}  ({src['bundle_files']} files)  -> {a['live_url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
