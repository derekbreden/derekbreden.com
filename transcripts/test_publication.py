"""The same boundary applies to search, helpers, titles, charts and the text export."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from test_build import INDEX_TABLES
import build
from publication import Publication, conversation_text


class PersonalArchive(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.local = self.root / "local.json"
        self.local.write_text(json.dumps({
            "publish_personal_conversations": True,
            "private_terms": ["Other Person"],
            "exclude_sessions": ["codex:excluded"],
            "withhold_turns": {"codex:family": [3]},
        }))
        self.rules = Publication(self.local)

    def test_an_archived_conversation_is_not_an_attachment_or_a_tool_log(self):
        for sep in ("### Attachment: invoice", "> [Attachment: photo.jpg]"):
            self.assertEqual(conversation_text("Question\n\n" + sep + "\nraw", "attachment", "claude_web"), "Question")
        self.assertEqual(conversation_text("raw", "attachment", "claude_web"), "")
        for origin in ("memory", "tool", "system"):
            self.assertEqual(conversation_text("raw", origin, "codex"), "")
        self.assertEqual(conversation_text("[Attached: photo.png]\n\nThanks", "attachment", "codex"), "Thanks")
        self.assertEqual(conversation_text("hello\n[Attached files on Mac:\nprivate]", "queue_op", "claude"), "hello")

    def test_the_code_alone_does_not_enable_personal_chats(self):
        self.assertFalse(Publication().personal)
        for v in ({}, {"publish_personal_conversations": "false"},
                  {"publish_personal_conversations": True, "private_terms": []}):
            self.local.write_text(json.dumps(v))
            with self.assertRaises(ValueError):
                Publication(self.local)
        with self.assertRaises(FileNotFoundError):
            Publication(self.root / "missing")

    def test_full_archive_is_independent_of_the_starting_project(self):
        root = Path.home() / "Developer"
        rows = []
        for project, path in [
            ("Developer", root), ("known", root / "known"),
            ("biography", root / "biography"), ("home", root / "home"),
            ("new", root / "new" / "nested"), ("", root / "untracked"),
            ("claude-memory", root / "claude-memory"), ("", None),
        ]:
            for parent in (None, "0"):
                sid = str(len(rows))
                rows.append(dict(session_key=f"codex:{sid}", runtime="codex", session_id=sid,
                                 project=project, cwd=str(path) if path else None,
                                 is_subagent=parent is not None, parent_id=parent))
        expected = {r["session_key"] for r in rows}
        rows.append(dict(session_key="claude_web:memory/note", runtime="claude_web",
                         session_id="memory/note", project="known", cwd=str(root),
                         is_subagent=False, parent_id=None))
        for repos in (set(), {"known"}, {"known", "new"}):
            with self.subTest(repos=repos):
                selected = build.public_sessions(rows[::-1], repos, set(), personal=True)
                self.assertEqual(set(selected), expected)

    def test_scrub_prose(self):
        for sample, unsafe in [
            ("person@sub.example.test", "person@"),
            ("You can call 202.555.0141", "0141"),
            ("A letter to 4122 Stone Park Ave.", "4122"),
            ("It was 41.99999, -114.99293", "99999"),
            ("Meet Other Person here", "Other Person"),
            ("658-00-1985", "658"),
            ("the password is mushroom!", "mushroom"),
            ("HOST_TOKEN=notarealtoken", "notareal"),
            ("-----BEGIN PRIVATE KEY-----\nabc", "abc"),
            ("https://drive.google.com/file/d/unlisted/view", "unlisted"),
            ("https://example.org/?X-Amz-Signature=hiddenvalue", "hiddenvalue"),
            ("4111 1111 1111 1111", "4111"),
            ("From: Someone\nA private letter", "letter"),
        ]:
            self.assertNotIn(unsafe, self.rules.clean(sample, "test:sample"), sample)
        safe = ("We met in August 2024. I shared my story in public https://example.com/words/ "
                "https://github.com/example/repo/blob/0123abcde0123abcde0123abcde0123abcdeabcd/1-Life%20by%20Year/1989-EVENT.txt#L34-L36")
        self.assertEqual(self.rules.clean(safe, "test:sample"), safe)

    def test_sensitive_references_removed_before_indexing(self):
        source, out = self.root / "index", self.root / "output"
        index = "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen"
        with closing(sqlite3.connect(source)) as db:
            db.executescript(INDEX_TABLES)
            def add(key, project, parent, turns, title="A regular title"):
                engine, uid = key.split(":")
                db.execute("INSERT INTO sessions VALUES (?,?,?,?,?,?,?,'','','2026-01-01T15:00:00Z','',?)",
                           (key, engine, uid, parent, bool(parent), title, project, len(turns)))
                for n, (origin, text) in enumerate(turns, 1):
                    role = "assistant" if origin == "assistant" else "user"
                    db.execute("INSERT INTO turns VALUES (?,?,?,?,?,?)", (key,n,role,origin,"2026-01-01T15:00:00Z",text))
            add("codex:family", "Developer", None, [("human","I have a question"), ("assistant","Go on"),
                 ("human",index), ("system","unpublishable"), ("tool","private log")],"Other Person")
            add("codex:aide", "hidden-folder", "family", [("assistant","as I said " + index)])
            add("codex:excluded", "harness", None, [("human","absent")])
            add("codex:other", "harness", "excluded", [("assistant","absent too")])
            add("codex:orphan", "harness", "missing", [("assistant","also absent")])
            add("codex:loose", "", None, [("human","A loose thought")])
            add("codex:story", "biography", None, [("human","My story")])
            add("claude_web:diary", "claude-ai", None, [("attachment","A question?\n### Attachment: hidden\nraw"), ("assistant","An answer.")])
            add("claude_web:memory", "claude-memory", None, [("memory","A summary")])
            db.commit()
        with patch.object(build.knew, "count", return_value=None):
            build.build_archive(source, out, None, use_gh=False, publication=self.rules)
        with closing(sqlite3.connect(out)) as db:
            self.assertEqual(dict(db.execute("SELECT id,repo FROM sessions")), {
                "codex:family":"Developer","codex:aide":"personal","codex:loose":"personal",
                "codex:story":"biography","claude_web:diary":"claude-ai"})
            self.assertEqual(db.execute("SELECT text, is_human FROM turns WHERE session_id='claude_web:diary' ORDER BY seq").fetchall(),
                             [("A question?",1),("An answer.",0)])
            self.assertEqual(db.execute("SELECT parent_id FROM sessions WHERE id='codex:aide'").fetchone(), ("codex:family",))
            self.assertEqual(db.execute("SELECT count(*) FROM turns_fts WHERE turns_fts MATCH 'sixteen OR raw OR privateNEVER'").fetchone(), (0,))
            self.assertNotIn(b"Other Person", out.read_bytes())
            before = build.dialogue_hash(out)
            db.execute("UPDATE turns SET text = 'My words' WHERE text = 'My story'")
            db.commit()
            self.assertNotEqual(before, build.dialogue_hash(out))
