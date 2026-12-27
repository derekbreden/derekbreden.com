"""python3 -m unittest discover -s zip"""

from datetime import datetime
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest import mock
import zipfile

import build
import pages

BIOGRAPHY = """<html><head><title>Not this</title><meta name="description" content="A life &amp; a dog"></head><body>
<header>Not this either</header><main><nav>Nor this</nav>
<h1>Derek Reed<br>Bredensteiner</h1>
<figure><img src="rose.jpg" alt="Rose at the farm"><figcaption>Rose &nbsp; · &nbsp; May 2026</figcaption></figure>
<details id="one"><summary><span>01 &nbsp; 1984–2001</span> <strong>Two houses</strong> <span>He began.</span></summary>
<p>He said <q>how big was Goliath?</q> and wrote <a href="https://example.com/a">a post</a>. See <a href="#one">above</a>.</p>
<details><summary>The farm</summary><blockquote>“I felt close.”<cite>Derek</cite></blockquote>
<ol><li>What do you feel?</li><li>Why?</li></ol></details></details>
<p><a href="#top">Back to top ↑</a></p><span aria-hidden="true">#</span></main><footer>Nor that</footer></body></html>"""
WORDS = """<main><section data-do="mean"><p class="a">So is (( ))  they are both</p><p>and &amp; [[ ]]</p></section>
<section><p>(it may be difficult</p></section></main>"""
GUIDE = "# Derek\n\n## In short\n\n- He lives in Lincoln.\n\n## How to reach him\n\n- Write to him.\n\n## What isn’t here\n\nAsk him.\n"


def site() -> dict[str, bytes]:
    glossary = {"definition": "Pairs.", "url": "https://derekbreden.com/idioms/", "entries": [{
        "term": "Card", "definition": "A box.", "interfaces": [{"name": "Desk", "example": "A card."}],
        "question": "Which?", "observation": "Both.", "implication": "So."}]}
    return {name: text.encode() for name, text in {
        "site/index.html": "<main>Front</main>",
        "site/llms.txt": GUIDE,
        "site/biography/index.html": BIOGRAPHY,
        "site/biography/rose.jpg": "a picture",
        "site/words/index.html": WORDS,
        "site/grail/words.txt": "Page 1\nsoda\n",
        "site/idioms/glossary.json": json.dumps(glossary),
        "site/recipes/index.html": '<meta name="description" content="What we eat on Sundays"><main><p>Chili</p></main>',
        "site/digest/index.html": "<main><p>The newest issue</p></main>",
        "site/digest/2026-12-26/index.html": '<title>An issue</title><main><p>All six stories</p></main>',
        "site/digest/2026-12-26/love/index.html": "<main><p>One story</p></main>",
        "portfolio/sites.toml": '[[project]]\nname = "Grail"\nurl = "/grail/"\nmedium = "Notebook"\nabout = "Leaks."\nalt = "A page."\n',
    }.items()}


def database(folder: Path, said: str = "I want a second faucet") -> Path:
    path = folder / "transcripts.sqlite3"
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE sessions (id TEXT, runtime TEXT, repo TEXT, is_subagent INTEGER, parent_id TEXT, title TEXT,
            model TEXT, started_at TEXT, ended_at TEXT, turn_count INTEGER, human_turns INTEGER);
        CREATE TABLE turns (id INTEGER PRIMARY KEY, session_id TEXT, seq INTEGER, role TEXT, origin TEXT,
            is_human INTEGER, timestamp TEXT, month TEXT, text TEXT);
    """)
    db.executemany("INSERT INTO sessions VALUES (?,?,?,?,?,?,?,?,?,?,?)", [
        ("claude_web:d", "claude_web", "chats", 0, None, "Reading", "", "2024-08-20T16:00:00Z", "2024-08-20T16:01:00Z", 2, 1),
        ("claude:a", "claude", "homesodamachine", 0, None, "Faucet: café / two", "opus", "2026-12-24T03:10:00Z", "2026-12-24T03:12:00Z", 3, 1),
        ("claude:a/agent-b", "claude", "homesodamachine", 1, "claude:a", "Look it up", "haiku", "2026-12-24T03:11:00Z", "2026-12-24T03:11:00Z", 1, 0),
        ("codex:c", "codex", "bomcad", 0, None, "…", "", "", "", 1, 1),
    ])
    db.executemany("INSERT INTO turns (session_id,seq,role,origin,is_human,timestamp,month,text) VALUES (?,?,?,?,?,?,?,?)", [
        ("claude_web:d", 1, "user", "human", 1, "2024-08-20T16:00:00Z", "2024-08", "What should I read?"),
        ("claude_web:d", 2, "assistant", "assistant", 0, "2024-08-20T16:01:00Z", "2024-08", "How about a mystery?"),
        ("claude:a", 1, "user", "human", 0, "2026-12-24T03:10:00Z", "2026-12", "copied from before"),
        ("claude:a", 2, "user", "human", 1, "2026-12-24T03:11:00Z", "2026-12", said),
        ("claude:a", 100, "assistant", "assistant", 0, "2026-12-24T03:12:00Z", "2026-12", "Which soda?"),
        ("claude:a/agent-b", 1, "user", "agent_brief", 0, "2026-12-24T03:11:00Z", "2026-12", "Find the faucet"),
        ("codex:c", 1, "user", "human", 1, "", "", "What day is it?"),
    ])
    db.commit()
    db.close()
    return path


class Pages(unittest.TestCase):
    def test_a_page_keeps_its_words_links_and_pictures(self):
        text = pages.to_text(BIOGRAPHY, "https://derekbreden.com/biography/", lambda address: address.rsplit("/", 1)[1])
        self.assertEqual(text, "\n".join([
            "# Derek Reed Bredensteiner", "",
            "[Picture: Rose at the farm rose.jpg]", "Rose · May 2026", "",
            "## Two houses", "", "01 1984–2001", "", "He began.", "",
            "He said “how big was Goliath?” and wrote a post (https://example.com/a). See above.", "",
            "### The farm", "", "> “I felt close.”", "> — Derek", "1. What do you feel?", "2. Why?", "",
        ]))

    def test_his_words_stay_exactly_as_he_typed_them(self):
        self.assertEqual(pages.typed_lines(WORDS), [["So is (( ))  they are both", "and & [[ ]]"], ["(it may be difficult"]])


class Zip(unittest.TestCase):
    def make(self, hour: int = 14, **changes) -> tuple[dict, dict[str, str]]:
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(build, "website", lambda commit: {**site(), **changes.get("site", {})}):
            now = datetime(2026, 12, 26, hour, 5, tzinfo=build.transcripts.CT_TZ)
            db = database(Path(folder), **({"said": changes["said"]} if "said" in changes else {}))
            manifest = build.make(Path(folder), db, "abc", now)
            with zipfile.ZipFile(Path(folder) / manifest["name"]) as archive:
                self.assertIsNone(archive.testzip())
                inside = {name.partition("/")[2]: archive.read(name).decode("utf-8-sig") for name in archive.namelist()}
        return manifest, inside

    def test_what_is_in_it(self):
        manifest, inside = self.make()
        self.assertEqual(manifest["name"], "derekbreden-as-of-2026-12-26.zip")
        self.assertEqual((manifest["as_of"], manifest["conversations"]), ("2026-12-26", 3))
        self.assertEqual(inside["website/biography/rose.jpg"], "a picture")
        self.assertIn("website/biography/rose.jpg]", inside["biography.txt"])
        self.assertNotIn("website/portfolio/sites.toml", inside)

        start = inside["START-HERE.txt"]
        for words in ("AS OF Dec 26, 2026", "at 2:05 pm", "He lives in Lincoln.", "Write to him.", "Ask him.", "the 3 messages"):
            self.assertIn(words, start)
        # Each issue of the digest is in there once. Nobody has written a line for the recipes yet.
        self.assertEqual([name for name in inside if name.startswith("digest")], ["digest/2026-12-26.txt"])
        self.assertIn("recipes.txt       What we eat on Sundays\n", start)
        self.assertEqual(inside["recipes.txt"], "Chili\n")

    def test_what_derek_typed_can_be_searched_alone(self):
        _, inside = self.make()
        code = build.code("claude:a")
        chat = f"transcripts/conversations/2026-12/2026-12-23-homesodamachine-faucet-cafe-two-{code}.txt"
        self.assertEqual(
            inside["transcripts/derek-typed/2026-12.txt"],
            f"# Everything Derek typed, 2026-12\n\n=== Dec 23, 2026, 9:11 pm · {code} ===\n\nI want a second faucet\n",
        )
        for line in ("=== Derek, copied from an earlier conversation · ", "=== Derek · Dec 23, 2026, 9:11 pm · #turn-2 ===",
                     "=== Claude · Dec 23, 2026, 9:12 pm · #turn-100 ===\n\nWhich soda?"):
            self.assertIn(line, inside[chat])
        self.assertIn(f"transcripts/conversations/undated/undated-bomcad-untitled-{build.code('codex:c')}.txt", inside)
        self.assertIn("What day is it?", inside["transcripts/derek-typed/undated.txt"])
        helper = next(text for name, text in inside.items() if name.startswith("transcripts/helpers/"))
        self.assertIn(f"Started by {chat}", helper)
        self.assertIn(chat, inside["transcripts/conversations.csv"])

    def test_claude_web_is_named_in_the_conversation_and_the_index(self):
        _, inside = self.make()
        typed = inside["transcripts/derek-typed/2024-08.txt"]
        self.assertIn("What should I read?", typed)
        self.assertNotIn("How about a mystery?", typed)
        chat = f"transcripts/conversations/2024-08/2024-08-20-chats-reading-{build.code('claude_web:d')}.txt"
        self.assertIn("=== Claude · Aug 20, 2024, 11:01 am · #turn-2 ===", inside[chat])
        self.assertIn("2024-08-20,chats,Claude,", inside["transcripts/conversations.csv"])
        self.assertIn("https://derekbreden.com/transcripts/s/claude_web/d", inside[chat])

    def test_only_something_new_changes_what_it_holds(self):
        first, later = self.make()[0], self.make(hour=18)[0]
        self.assertEqual(first["contents_sha256"], later["contents_sha256"])
        self.assertNotEqual(first["contents_sha256"], self.make(said="soda")[0]["contents_sha256"])

    def test_it_stops_for_what_never_goes_out(self):
        with self.assertRaisesRegex(ValueError, "never goes out"):
            self.make(said="ghp_" + "a" * 36)
        with self.assertRaisesRegex(ValueError, "no part called 'In short'"):
            self.make(site={"site/llms.txt": b"# Derek\n"})


if __name__ == "__main__":
    unittest.main()
