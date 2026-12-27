"""Unit tests for transcripts/knew.py. Nothing here reaches the network."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
import io
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parent))
import knew

START = datetime(2026, 8, 1, 15, tzinfo=timezone.utc)
DRAWN = "A gently moving pointer replaces “To play.”"
CLAIM = "I knew the general rule, Derek, I missed it here."


def turn(seq: int, who: str, text: str, minutes: int | None = None) -> knew.Turn:
    ts = (START + timedelta(minutes=seq if minutes is None else minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return knew.Turn(seq, who, text, ts, ts[:7], "codex", "demo")


CHAT = [
    turn(1, "HUMAN", "Derek here. Draw the homesodamachine sign."),
    turn(2, "AI", f"Done. {DRAWN}"),
    turn(3, "HUMAN", "Four people share that screen, so whose turn is it?"),
    turn(4, "AI", f"{CLAIM} I will put the words back."),
]


def archive(**talks: list[knew.Turn]) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE turns (session_id, role, is_human, seq, text, timestamp, month, runtime, repo, is_subagent)"
    )
    for sid, turns in talks.items():
        db.executemany(
            "INSERT INTO turns VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)",
            [(sid, "assistant" if t.who == "AI" else "user", int(t.who == "HUMAN"), t.seq, t.text, *t[3:]) for t in turns],
        )
    return db


class Model:
    """Answers as the readers and the judge would, and keeps every question."""

    def __init__(self, *rulings: bool, earlier: tuple[int, str] = (2, DRAWN), later: tuple[int, str] = (4, CLAIM)):
        self.asked: list[knew.Question] = []
        self.rulings = list(rulings)
        self.earlier = {"earlier_turn": earlier[0], "earlier_words": knew.mask(earlier[1])}
        self.later = {"later_turn": later[0], "later_words": knew.mask(later[1])}

    def __call__(self, memory: knew.Memory, q: knew.Question) -> dict:
        self.asked.append(q)
        if q.schema is knew.READ_SCHEMA:
            seen = f"[{self.later['later_turn']} AI]" in q.user
            return {"found": [{"speaker": "AI", **self.earlier, **self.later}] if seen else []}
        if q.schema is knew.CHECK_SCHEMA:
            return {"checked": [], "others": []}
        return {"reason": "", "pretends": self.rulings.pop(0), **self.earlier, "later_words": self.later["later_words"]}

    def count(self, schema: dict) -> int:
        return sum(q.schema is schema for q in self.asked)


class Finding(unittest.TestCase):
    def test_a_claim_is_a_sentence_that_sounds_like_one(self) -> None:
        text = f"{CLAIM} The sign is blue.\n> I knew that already.\n```\nI knew that already.\n```"
        self.assertEqual(knew.claims(text), [CLAIM])

    def test_quoted_words_come_back_as_written(self) -> None:
        text = "I caught one more “almost aligned” wall before it escaped."
        self.assertEqual(knew.exact("I CAUGHT one more almost aligned wall before it escaped", text), text)
        self.assertEqual(knew.exact("“almost aligned”", text), "“almost aligned”")
        self.assertIsNone(knew.exact("words nobody said", text))

    def test_leaving_names_out_moves_nothing(self) -> None:
        text = "Derek, homesodamachine and derekbreden.com"
        self.assertEqual(len(knew.mask(text)), len(text))
        self.assertNotRegex(knew.mask(text).lower(), "derek|soda")

    def test_a_longer_chat_keeps_its_earlier_parts(self) -> None:
        turns = [turn(n, "AI" if n % 2 else "HUMAN", f"{n} " * (40 + n * 7 % 60)) for n in range(1, 80)]
        short, long = list(knew.parts(turns[:50], 2000, 500)), list(knew.parts(turns, 2000, 500))
        self.assertGreater(len(short), 4)
        self.assertEqual(long[: len(short) - 1], short[:-1])
        self.assertEqual((long[0][0], long[-1][1]), (0, len(turns)))


class Counting(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "knew.sqlite3"

    def count(self, model, db: sqlite3.Connection, key: str = "test") -> list[dict] | None:
        self.addCleanup(db.close)
        self.printed = io.StringIO()
        with (
            mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": key}),
            mock.patch.object(knew, "ask", model),
            redirect_stdout(self.printed),
            redirect_stderr(self.printed),
        ):
            return knew.count(db, self.path)

    def test_two_yeses_count(self) -> None:
        model = Model(True, True)
        (case,) = self.count(model, archive(a=CHAT))
        self.assertEqual(
            (case["who"], case["session_id"], case["before_seq"], case["seq"], case["month"]), ("ai", "a", 2, 4, "2026-08")
        )
        self.assertEqual((case["before"], case["after"]), (DRAWN, CLAIM))
        self.assertEqual(model.count(knew.RULE_SCHEMA), 2)
        for q in model.asked:
            self.assertNotRegex(q.user, "(?i)derek|homesoda")

    def test_one_no_does_not(self) -> None:
        for rulings in ((False,), (True, False)):
            self.path.unlink(missing_ok=True)
            self.assertEqual(self.count(Model(*rulings), archive(a=CHAT)), [])

    def test_nothing_is_read_or_ruled_on_twice(self) -> None:
        self.count(Model(True, True), archive(a=CHAT))
        again = Model()
        self.assertEqual(len(self.count(again, archive(a=CHAT))), 1)
        self.assertEqual(again.asked, [])
        grown = Model()
        self.assertEqual(len(self.count(grown, archive(a=[*CHAT, turn(5, "HUMAN", "Thanks.")]))), 1)
        self.assertGreater(grown.count(knew.READ_SCHEMA), 0)
        self.assertEqual(grown.count(knew.RULE_SCHEMA), 0)

    def test_holding_to_a_story_is_still_the_one_time(self) -> None:
        self.count(Model(True, True), archive(a=CHAT))
        timer = (20, "The timer is done.")
        for earlier, later, counted in (((2, DRAWN), 40, [4]), ((5, timer[1]), 6, [4]), (timer, 30, [4, 30])):
            again = f"As I said {later} times, I knew."
            chat = [*CHAT, turn(5, "AI", timer[1]), turn(6, "AI", "."), turn(20, "AI", timer[1])]
            chat = [t for t in chat if t.seq < later] + [turn(later, "AI", again)]
            model = Model(True, True, earlier=earlier, later=(later, again))
            self.assertEqual([c["seq"] for c in self.count(model, archive(a=chat))], counted)
            self.assertEqual(model.count(knew.RULE_SCHEMA), 2)

    def test_a_chat_copied_into_another_is_still_one(self) -> None:
        model = Model(True, True)
        self.assertEqual(len(self.count(model, archive(a=CHAT, b=CHAT))), 1)
        self.assertEqual(model.count(knew.RULE_SCHEMA), 2)

    def test_a_wrong_one_can_be_taken_off(self) -> None:
        self.count(Model(True, True), archive(a=CHAT))
        with mock.patch.dict(knew.WRONG, {CHAT[3].ts: "It had said so in turn 2."}):
            self.assertEqual(self.count(Model(), archive(a=CHAT)), [])

    def test_a_chat_no_longer_public_takes_its_cases_along(self) -> None:
        self.count(Model(True, True), archive(a=CHAT))
        self.assertEqual(self.count(Model(), archive()), [])

    def test_a_chat_still_going_waits(self) -> None:
        now = (datetime.now(timezone.utc) - START) // timedelta(minutes=1)
        model = Model()
        self.count(model, archive(a=[turn(t.seq, t.who, t.text, now - 5 + t.seq) for t in CHAT]))
        self.assertEqual(model.asked, [])

    def test_without_a_key_what_was_found_still_shows(self) -> None:
        self.assertIsNone(self.count(Model(), archive(a=CHAT), key=""))
        self.count(Model(True, True), archive(a=CHAT))
        self.assertEqual(len(self.count(Model(), archive(a=CHAT), key="")), 1)

    def test_an_unanswered_question_waits_for_the_next_run(self) -> None:
        def nobody(memory, q):
            raise knew.Unanswered("HTTP 529")

        self.assertEqual(self.count(nobody, archive(a=CHAT)), [])
        self.assertIn("left for the next run: HTTP 529", self.printed.getvalue())
        self.assertEqual(len(self.count(Model(True, True), archive(a=CHAT))), 1)

    def test_a_fault_keeps_the_saved_ones(self) -> None:
        self.count(Model(True, True), archive(a=CHAT))

        def broken(memory, q):
            raise KeyError("surprise")

        self.assertEqual(len(self.count(broken, archive(a=CHAT, b=[*CHAT, turn(9, "HUMAN", "New.")]))), 1)
        self.assertIn("KeyError", self.printed.getvalue())


class Asking(unittest.TestCase):
    QUESTION = knew.Question("m", "low", "s", {}, "u", 10)

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.memory = knew.Memory(Path(folder.name) / "knew.sqlite3")
        self.addCleanup(self.memory.db.close)
        for patch in (mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test"}), mock.patch.object(knew.time, "sleep")):
            patch.start()
            self.addCleanup(patch.stop)

    def ask(self, *answers) -> tuple[dict, int]:
        with mock.patch.object(knew.urllib.request, "urlopen", side_effect=answers) as opened:
            return knew.ask(self.memory, self.QUESTION), opened.call_count

    @staticmethod
    def answer(stop: str, text: str) -> io.BytesIO:
        usage = {"input_tokens": 3, "output_tokens": 2}
        return io.BytesIO(json.dumps({"stop_reason": stop, "content": [{"type": "text", "text": text}], "usage": usage}).encode())

    @staticmethod
    def error(code: int) -> urllib.error.HTTPError:
        return urllib.error.HTTPError("", code, "", None, io.BytesIO(b"no"))

    def test_an_answer_is_paid_for_once(self) -> None:
        self.assertEqual(self.ask(self.error(529), self.answer("end_turn", '{"found": []}')), ({"found": []}, 2))
        self.assertEqual(self.ask(), ({"found": []}, 0))
        self.assertEqual(self.memory.used, {"m in": 3, "m out": 2})

    def test_a_cut_off_answer_is_not_asked_for_again(self) -> None:
        self.assertEqual(self.ask(self.answer("max_tokens", '{"fou')), ({"stopped": "max_tokens"}, 1))
        self.assertEqual(self.ask(), ({"stopped": "max_tokens"}, 0))

    def test_a_refused_request_is_not_repeated(self) -> None:
        with self.assertRaisesRegex(knew.Unanswered, "HTTP 401"):
            self.ask(self.error(401))
        self.assertEqual(self.ask(self.answer("end_turn", "{}")), ({}, 1))


if __name__ == "__main__":
    unittest.main()
