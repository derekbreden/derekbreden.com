"""Unit tests for the public transcript archive and its charts."""

from __future__ import annotations

from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build

INDEX_TABLES = """
    CREATE TABLE sessions(session_key, runtime, session_id, parent_id, is_subagent,
                          title, project, cwd, model, started_at, ended_at, turn_count);
    CREATE TABLE turns(session_key, seq, role, origin, timestamp, text);
"""


class Publisher(unittest.TestCase):
    def test_large_upload_writes_small_blocks_with_the_original_length(self):
        body = b"abc" * 50000
        with patch.object(build.urllib.request, "urlopen") as open_request:
            build._r2_request("PUT", "test", "bucket", "test.db", "test", "test", body)
            request = open_request.call_args.args[0]
            blocks = list(request.data)
            self.assertEqual(request.get_header("Content-length"), str(len(body)))
            self.assertLessEqual(max(map(len, blocks)), 65536)
            self.assertEqual(b"".join(blocks), body)

    def test_upload_serializes_snapshot_and_manifest_but_local_build_does_not(self):
        with TemporaryDirectory() as temp, patch.object(build, "DEFAULT_OUT_DIR", Path(temp)):
            def try_lock(args):
                with (Path(temp) / "publish.lock").open("a") as other:
                    def attempt():
                        build.fcntl.flock(other, build.fcntl.LOCK_EX | build.fcntl.LOCK_NB)
                    if args.upload:
                        self.assertRaises(BlockingIOError, attempt)
                    else:
                        attempt()

            for flags in (["--upload"], []):
                with patch.object(sys, "argv", ["build.py", *flags]), patch.object(build, "publish", try_lock):
                    build.main()


class DatesAndTitles(unittest.TestCase):
    def test_a_late_chat_belongs_to_the_day_it_was_typed(self) -> None:
        self.assertEqual(f"{build.central('2026-09-01T04:30:00Z'):%Y-%m-%d %H}", "2026-08-31 23")
        self.assertEqual(f"{build.central('2026-12-22T05:30:00.250'):%Y-%m-%d %H}", "2026-12-21 23")
        for missing in (None, "", "yesterday"):
            self.assertIsNone(build.central(missing))

    def test_months_run_on_across_a_year_and_an_empty_one(self) -> None:
        self.assertEqual(build.month_range("2026-11", "2027-02"), ["2026-11", "2026-12", "2027-01", "2027-02"])
        self.assertEqual(build.month_range("2026-11", "2026-11"), ["2026-11"])

    def test_an_id_or_a_stand_in_is_not_a_title(self) -> None:
        chat = "c0135ca2-8e00-4da3-80f2-b3cf2c5e88db"
        for title in (chat, f"{chat}/agent-aa3bfe20f727eb9b6", "Side chat", "Untitled session"):
            self.assertTrue(build.NO_NAME_RE.match(title))
        for title in (f"Look at {chat}", "Side chat colors"):
            self.assertFalse(build.NO_NAME_RE.match(title))


class Names(unittest.TestCase):
    """Every row says what its chat was about, in plain words."""

    def archive(self, folder: str, titles: dict[str, str]) -> Path:
        """A teapot chat, with an aide who said something before it was asked anything."""
        source, archive = Path(folder) / "index", Path(folder) / "archive"
        source.unlink(missing_ok=True)
        with closing(sqlite3.connect(source)) as db:
            db.executescript(INDEX_TABLES)
            for key, title in titles.items():
                db.execute("INSERT INTO sessions VALUES (?,'claude',?,?,?,?,'harness','','','2026-09-01T04:12:00Z','',2)",
                           (f"claude:{key}", key, "chat" if key != "chat" else None, key != "chat", title))
                db.executemany("INSERT INTO turns VALUES (?,?,?,?,'2026-09-01T04:30:00Z',?)", [
                    (f"claude:{key}", 1, "assistant", "assistant", "Findings sent to the parent agent."),
                    (f"claude:{key}", 2, "user", "agent_brief", f"**Weigh** the `{key}` lid.\n\nThen report."),
                ])
            db.commit()
        with patch.object(build.knew, "count", return_value=None):
            build.build_archive(source, archive, None, use_gh=False)
        return archive

    def test_marks_links_and_paths_come_off(self) -> None:
        for title, name in {
            "**Seam** audit of `lid.step`": "Seam audit of lid.step",
            "## Teapot\nIt drips.": "Teapot",
            "> Teapot": "Teapot",
            "Read [the brief](file:///tmp/tea/brief.md) first": "Read the brief first",
            "[the brief](/tmp/tea/bri": "the brief",
            "Compare /tmp/tea/lid.step with ~/tea/cup.step": "Compare lid.step with cup.step",
            "Set [value](NAME) on a <lid>": "Set [value](NAME) on a lid",
            "Open https://www.example.com/3d#lid=2 and turn it": "Open example.com and turn it",
            "# Files mentioned by the user:\n\n## lid.png: /tmp/lid.png\n\n## My request:\nFix the lid": "Fix the lid",
            "Pour 2 > 1 cups - slowly": "Pour 2 > 1 cups - slowly",
        }.items():
            self.assertEqual(build.plain_name(title), name)
        self.assertEqual(build.plain_name("Weigh the lid, then the cup", 14), "Weigh the lid…")
        self.assertEqual(build.plain_name("Weigh the lid", 13), "Weigh the lid")

    def test_a_helper_is_never_named_by_its_own_report(self) -> None:
        with TemporaryDirectory() as folder:
            archive = self.archive(folder, {"chat": "**Teapot**", "a": "Seam audit · **Teapot**", "b": ""})
            with closing(sqlite3.connect(archive)) as db:
                self.assertEqual(dict(db.execute("SELECT id, title FROM sessions")), {
                    "claude:chat": "Teapot", "claude:a": "Seam audit · Teapot", "claude:b": "Weigh the b lid. Then report.",
                })

    def test_a_name_passes_the_same_privacy_check_as_a_turn(self) -> None:
        with (TemporaryDirectory() as folder, patch.object(build, "scrub", str),
              self.assertRaisesRegex(RuntimeError, "aws_key.*the name of claude:a")):
            self.archive(folder, {"chat": "Teapot", "a": "Look at AKIA" + "TEAPOTLID" + "7" * 7})

    def test_a_better_name_alone_is_published(self) -> None:
        with TemporaryDirectory() as folder:
            before, same, after = (
                {"sessions": 2, "names_sha256": build.names_hash(self.archive(folder, {"chat": "Teapot", "a": name}))}
                for name in ("a", "a", "Seam audit · Teapot")
            )
            snapshot = Path(folder) / "latest.db.zst"
            snapshot.write_bytes(b"teapot")
            remote = (200, json.dumps(before).encode())
            with (patch.dict(build.os.environ, {"DOOR_R2_TOKEN": "test"}), patch.object(build, "_cf_token_id"),
                  patch.object(build, "_r2_request", side_effect=lambda how, *_, **__: remote if how == "GET" else (200, b""))):
                self.assertFalse(build.upload_to_r2(snapshot, same, only_if_changed=True))
                self.assertTrue(build.upload_to_r2(snapshot, after, only_if_changed=True))


class PublicationBoundary(unittest.TestCase):
    def test_public_checkout_does_not_make_a_private_order_public(self):
        def chat(key, project, parent=None):
            return dict(session_key="test:" + key, runtime="test", session_id=key, parent_id=parent,
                        project=project, cwd="/Developer/" + project, is_subagent=parent is not None)

        rows = [
            chat("nested", "harness", "aide"), chat("aide", "harness", "root"),
            chat("root", "Developer"), chat("missing", "harness", "unknown"),
            chat("cycle1", "harness", "cycle2"), chat("cycle2", "harness", "cycle1"),
            chat("exception", "harness"), chat("child", "harness", "exception"),
            chat("ordinary", "harness"), chat("work", "harness", "ordinary"),
            chat("unnamed", "", "ordinary"), chat("private", "other", "ordinary"),
        ]
        for order in (rows, list(reversed(rows))):
            selected = build.public_sessions(order, {"harness"}, {"test:exception"})
            self.assertEqual(set(selected), {"test:ordinary", "test:work", "test:unnamed"})

    def test_only_local_session_keys_are_used(self):
        with TemporaryDirectory() as root, patch.object(Path, "home", return_value=Path(root)):
            path = Path(root) / ".config/transcript-publish/private-sessions.txt"
            self.assertEqual(build.private_sessions(), set())
            path.parent.mkdir(parents=True)
            path.write_text("# Personal exception\n  test:item  \n\n")
            self.assertEqual(build.private_sessions(), {"test:item"})


class WordHistory(unittest.TestCase):
    def test_count_only_the_speakers_prose(self) -> None:
        text = "> Quoted from the other speaker\n\nStay here.\n```js\nlet code = true;\n```\nThanks."
        self.assertEqual(build.word_count(text), 3)
        for prompt in (
            "# Selected text:\n\n## Selection 1\nSomething else.\n\n## My request:\nMy words",
            "[Attached: Photo 1.jpg]\n\n@[Quote] My words",
            "[Chat Mode — Intellectual Partner]\nInstructions\n---\n\nMy words\n\n[Attached files on Mac:\n- a.png]",
        ):
            self.assertEqual(build.word_count(build.human_prose(prompt)), 2)
        self.assertEqual(build.word_count(build.human_prose("[Attached image]")), 0)

    def test_personal_cli_and_automated_jobs(self) -> None:
        self.assertTrue(build.human_input("cli_input", str(build.PERSONAL_CLI_ROOT / "project")))
        self.assertFalse(build.human_input("cli_input", str(build.PERSONAL_CLI_ROOT) + "-scratch"))
        self.assertFalse(build.human_input("cli_input", None))
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.db"
            self.assertEqual(build.codex_exec_sessions(path), set())
            db = sqlite3.connect(path)
            db.executescript("""
                CREATE TABLE threads(id, source);
                INSERT INTO threads VALUES ('job', 'exec'), ('chat', 'vscode');
            """)
            db.close()
            self.assertEqual(build.codex_exec_sessions(path), {"codex:job"})

    def test_daily_totals_in_archive_and_fallback(self) -> None:
        with TemporaryDirectory() as tmp:
            source, archive, fallback = (Path(tmp) / n for n in ("index", "archive", "stats.json"))
            db = sqlite3.connect(source)
            db.executescript(INDEX_TABLES)
            for key, repo, sub in (("a", "harness", 1), ("b", "harness", 0),
                                   ("c", "harness", 0), ("job", "harness", 0), ("p", "private", 0)):
                db.execute("INSERT INTO sessions VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (
                    f"codex:{key}", "codex", key, "b" if sub else None, sub, "Test", repo,
                    str(build.PERSONAL_CLI_ROOT / repo), "", "2026-09-01T04:12:00Z", "", 5,
                ))
            # a inherits the reply from b, and c forks b. Only one copy belongs to the main chat.
            for key in ("a", "b", "c"):
                db.execute("INSERT INTO turns VALUES (?,1,'user','human','2026-09-01T04:30:00Z','One two')",
                           (f"codex:{key}",))
                db.execute("INSERT INTO turns VALUES (?,2,'assistant','assistant','2026-09-01T04:31:00Z','Three four five')",
                           (f"codex:{key}",))
            db.executescript("""
                INSERT INTO turns VALUES
                    ('codex:b',3,'user','cli_input','2026-09-01T05:00:00Z','Six'),
                    ('codex:b',4,'user','relay','2026-09-01T05:01:00Z','Skip this'),
                    ('codex:b',5,'tool_summary','tool','2026-09-01T05:02:00Z','Skip this'),
                    ('codex:a',3,'assistant','assistant','2026-09-01T05:03:00Z','Seven eight'),
                    ('codex:a',4,'user','agent_brief','2026-09-01T05:04:00Z','Skip this'),
                    ('codex:job',1,'user','attachment','2026-09-01T05:05:00Z','Scripted brief'),
                    ('codex:p',1,'user','human','2026-09-01T05:06:00Z','Skip this'),
                    ('codex:b',6,'assistant','assistant','2026-09-03T05:00:00Z','Nine');
            """)
            db.close()
            with (patch.object(build.knew, "count", return_value=None),
                  patch.object(build, "DEFAULT_INDEX_DB", source),
                  patch.object(build, "codex_exec_sessions", return_value={"codex:job"})):
                stats = build.build_archive(source, archive, fallback, use_gh=False)
            self.assertEqual(stats["words_by_day"], [
                {"date": "2026-08-31", "human_words": 2, "assistant_words": 3, "subagent_words": 0},
                {"date": "2026-09-01", "human_words": 1, "assistant_words": 2, "subagent_words": 2},
                {"date": "2026-09-03", "human_words": 0, "assistant_words": 1, "subagent_words": 0},
            ])
            self.assertEqual(stats["totals"]["ratio"], 2.0)
            for k in ("human_words", "assistant_words", "subagent_words"):
                self.assertEqual(sum(d[k] for d in stats["words_by_day"]), stats["totals"][k])
            db = sqlite3.connect(archive)
            self.assertEqual(json.loads(db.execute("SELECT v FROM meta WHERE k='stats_json'").fetchone()[0]), stats)
            db.close()
            self.assertEqual(json.loads(fallback.read_text()), stats)


if __name__ == "__main__":
    unittest.main()
