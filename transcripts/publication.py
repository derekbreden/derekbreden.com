"""Local publication choices and the boundary between a conversation and its inputs.

An opt-in on the publishing Mac covers personal conversations. The repository
never supplies that permission, names to mask or session IDs to withhold.
"""

from __future__ import annotations

from pathlib import Path
import json
import re


def pattern(source: str) -> re.Pattern:
    return re.compile(source, re.I | re.M)


# A Claude web export can put the question and megabytes of OCR in one turn.
# The question is the part before the first attached document.
ATTACHED = pattern(r"^[ \t]*(?:#{1,4} +Attachment:|> ?\[Attachment:|\[Attached files on Mac:)")
PRIVATE_KEY = pattern(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?(?:-----END [A-Z0-9 ]*PRIVATE KEY-----|\Z)")
CONTACT = pattern(r"(?<![\w.+-])[\w.+%-]{1,96}@(?:[\w-]{1,63}\.)+[a-z]{2,24}\b")
NUMBER = pattern(r"(?<!\d)(?:(?:\+?1[ .-]?)?\(?[2-9]\d\d\)?[ .-]?[2-9]\d\d[ .-]?\d{4}|\d{3}[- ]\d{2}[- ]\d{4}|(?:\d[ -]?){13,19})(?!\d)")
# Restrict this exception to citations of sessions actually in the index.
CITATION = re.compile(r"https://derekbreden[.]com/transcripts/s/([a-z_-]+)/([a-z0-9-]+)(?=[?#)])")
ADDRESS = pattern(
    r"\b\d{1,6}[ -](?!with (?:both|all) parts in place\b)(?:[a-z\d.'’-]{1,27}[ \t]+){1,4}"
    r"(?:street|avenue|drive|lane|boulevard|blvd|court|road|way|circle|trail|place|terrace|"
    r"parkway|highway|plaza|ct|rd|cir|st|pl|dr|ln|ave|ter|trl|pkwy|hwy)\b"
    r"|(?<!\d)[+-]?\d{1,2}\.\d{4,}[, °\t]+[-+−]?\d{2,3}\.\d{4,}"
)
SECRET = pattern(
    r"\b(?:AIza[\w-]{30,}|ya29\.[\w.-]{18,}|xox[a-z]-[\w-]{10,}|"
    r"(?:pk|sk|rk)_(?:test|live)_[\w-]{8,}|whsec_[\w-]{15,}|eyJ[\w-]{12,}\.[\w-]+\.[\w-]+|"
    r"ASIA[A-Z0-9]{16}|[a-z\d+_=]{48,})\b"
    r"|(?<![a-z0-9])(?:[0-9a-z+_/-]{28,}[+/][0-9a-z+_/-]{24,}={1,2})(?![a-z0-9])"
    r"|(?:https?|postgres(?:ql)?|mysql|rediss?|mongodb)://[^\s/]{1,100}:[^\s/]{1,200}@"
    r"|(?:[?&](?:[^&\s]{0,24}(?:sig(?:nature)?|token|key|secret|password|code|auth|credential))=)[^\s&]+"
    r"|\b(?:\w{1,60}[_-])?(?:password|passphrase|passwd|pwd|auth(?:orization)?|bearer|cookie|"
    r"token|api[ _-]?key|secret(?:[ _-]?key)?|access[ _-]?key|private[ _-]?key|pin|"
    r"(?:verification|security|recovery|login|pairing|one[ -]time)[ -]?code)"
    r"['\"*~ ]{0,6}(?:[:=]| is | was )[^\n]{1,512}"
)
PRIVATE_LINK = pattern(
    r"\b(?:https?://(?:[\w-]+\.)*(?:docs\.google\.com|drive\.google\.com|mail\.google\.com|"
    r"photos\.google\.com|calendar\.google\.com|icloud\.com|dropbox\.com|atlassian\.net|"
    r"localhost|127\.0\.0\.1|10(?:\.\d+){3}|192\.168\.\d+\.\d+|[\w.-]+\.local)\b|"
    r"file://|mailto:|(?:https?://)?(?:claude\.ai/chat|chatgpt\.com/c)/)[^\s)<>]*"
)
ACCOUNT = pattern(
    r"\b(?:ssn|social security (?:no\.?|number)|(?:bank|account|routing|card|policy|loan|tracking|"
    r"confirmation|order|invoice|license|reservation|booking|patient|record|member|passport)"
    r"(?:[ _-]?(?:no\.?|number|id)|[ \t]*#)|one[ -]time passcode|door code)"
    r"[ \t*:=#-]{0,12}(?:(?:is|was) )?[\w./-]*\d[\w./ -]*"
)
RISK = pattern(
    r"^(?:> *)?(?:From|To|Cc|Bcc|Sent|Subject|Reply-To|Delivered-To):[ \t]+|"
    r"\b(?:pay ?stubs?|tax (?:return|document)|closing disclosure|bank statement|"
    r"routing number|credit card number|mortgage (?:payment|balance|statement)|"
    r"confirmation number|driver.?s licen[cs]e (?:number|no\.?)|wire transfer|"
    r"social security number|account number|financial records|"
    r"shipping address|billing address|recovery (?:phrase|codes)|seed phrase)\b"
)
NET = pattern(
    r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])"
    r"|\b(?:[a-f0-9]{2}[:-]){5}[a-f0-9]{2}\b"
    r"|\b(?:[\w-]+\.)+(?:local|internal|corp|lan)(?:[/:][^\s)>]*)?\b"
)
# A long line can contain a pasted document or key. Bound the search on
# either side of an address so a base64 image never takes quadratic time.
KEY_LABELS = ("aiza", "ya29", "xox", "_live_", "_test_", "whsec_", "eyj", "asia", "://", "=", "password",
              "passwd", "passphrase", "pwd", "auth", "bearer", "cookie", "token", "key", "secret", "pin", "code")
SENSITIVE = ("from:", "to:", "cc:", "sent:", "subject:", "pay", "tax", "closing", "bank", "routing",
             "card", "mortgage", "confirmation", "licen", "wire", "social", "account", "financial",
             "shipping", "billing", "recovery", "seed")
RELATIVE = pattern(
    r"\b(?:mother|father|mom|dad|sister|brother|nephew|niece|cousin|daughter|husband|wife|"
    r"ex[- ]?(?:wife|husband)|co[- ]?worker|colleague|girlfriend|boyfriend)\b"
)
CARE = pattern(
    r"\b(?:stroke|seizure|heart attack|cancer|on medication|diagnosed|medical records?|chemotherapy|"
    r"surgery|hospitalized|hospitalisation|mri|brain injury|psychosis|schizophrenia|"
    r"dementia|suicide|in the hospital|hospice|addiction)\b"
)
REDACTIONS = [(SECRET, "credential"), (PRIVATE_LINK, "private link"), (CONTACT, "email"),
              (NUMBER, "number"), (ADDRESS, "address"), (ACCOUNT, "account"), (NET, "network")]


def conversation_text(text: str, origin: str, runtime: str) -> str:
    if origin in {"system", "tool", "memory"}:
        return ""
    if origin == "attachment" or "### Attachment:" in text or "[Attached" in text or "> [Attachment:" in text:
        text = re.sub(r"^\[Attached(?:: [^\n]*?| image)\][ \t]*$", "", text, flags=re.M).lstrip()
        match = ATTACHED.search(text)
        if match:
            text = text[:match.start()].rstrip()
        elif origin == "attachment" and runtime == "claude_web":
            # Unknown export format. Do not guess where the scan begins.
            return ""
    return text


class Publication:
    def __init__(self, path: Path | None = None):
        settings = {} if path is None else json.loads(path.read_text())
        self.personal = path is not None
        if self.personal and settings.get("publish_personal_conversations") is not True:
            raise ValueError("Missing local permission for personal conversations")
        self.exclude = set(settings.get("exclude_sessions", []))
        self.hide = settings.get("withhold_turns", {})
        self.private = None
        self.terms = ()
        self.fragments = settings.get("private_fragments", [])
        if any(not isinstance(word,str) or not word for word in self.fragments):
            raise ValueError("A private fragment must be a nonempty string")
        self.copied: set[tuple[str, ...]] = set()
        self.ids: set[str] = set()
        self.numbered_paths: set[tuple[str, str]] = set()
        if self.personal:
            words = settings["private_terms"]
            if not words or any(not isinstance(w, str) or not w.strip() for w in words):
                raise ValueError("Check the local list of private terms")
            self.ids = {k.partition(":")[2] for k in self.exclude}
            self.terms = tuple(word.lower() for word in words)
            self.private = pattern(r"\b(?:" + "|".join(map(re.escape, sorted(words, key=len, reverse=True))) + r")\b")

    def protect_copies(self, db, excluded: set[str]) -> None:
        """A later answer or an aide in another room can quote a private one."""
        self.ids.update(k.partition(":")[2] for k in excluded)
        self.numbered_paths = {(runtime, sid) for runtime, sid in db.execute("SELECT runtime, session_id FROM sessions")
                               if sid and NUMBER.search(sid) and f"{runtime}:{sid}" not in excluded}
        for key in excluded | self.hide.keys():
            for seq, text in db.execute(
                "SELECT seq, text FROM turns WHERE session_key=? AND origin NOT IN ('tool','system','memory')",
                (key,),
            ):
                if key not in excluded and seq not in self.hide[key]:
                    continue
                words = (text or "").partition("### Attachment:")[0].lower().split()
                for start in range(0, len(words) - 15, 12):
                    self.copied.add(tuple(words[start:start+16]))

    def is_copy(self, text: str) -> bool:
        if not self.copied:
            return False
        words = text.lower().split()
        return any(tuple(words[i:i+16]) in self.copied for i in range(len(words) - 15))

    def clean(self, text: str, session: str, seq: int = 0) -> str:
        if not text:
            return ""
        if seq in self.hide.get(session, []):
            return "[private passage]"
        if self.ids and any(i and i in text for i in self.ids):
            return "[private passage]"
        if self.is_copy(text):
            return "[private passage]"
        if "PRIVATE KEY" in text.upper():
            text = PRIVATE_KEY.sub("[redacted private key]", text)
        flat = text.lower()
        for fragment in self.fragments:
            if fragment.lower() in flat:
                text = re.sub(re.escape(fragment), "[private]", text, flags=re.I)
        if self.private and any(term in flat for term in self.terms):
            text = self.private.sub("[private]", text)
        if RELATIVE.search(text) and CARE.search(text):
            text = "\n\n".join("[private passage]" if RELATIVE.search(p) and CARE.search(p) else p
                                for p in text.split("\n\n"))
        if any(word in flat for word in SENSITIVE) and RISK.search(text):
            text = "\n\n".join("[private passage]" if RISK.search(p) else p for p in text.split("\n\n"))
        digits = re.search(r"\d", text)
        long_number = digits and re.search(r"\d{2}", text)
        if "data:" in flat and "base64," in flat:
            text = re.sub(r"(?i)data:[^\s,]*base64,[\w+/=]+", "[attachment]", text)
        if "://" in text and re.search(r"(?i)https?://[^\s/]+:[^\s/]+@", text):
            text = re.sub(r"(?i)https?://[^\s/]+:[^\s/]+@", "[private link]@", text)
        for regex, label in REDACTIONS:
            if regex is SECRET and not (any(tag in flat for tag in KEY_LABELS)
                                        or re.search(r"[A-Za-z0-9_+=/-]{48}", text)):
                continue
            if regex is NUMBER and not long_number:
                continue
            if regex is CONTACT and "@" not in text:
                continue
            if regex in (NUMBER, ADDRESS, ACCOUNT) and not digits:
                continue
            if regex is PRIVATE_LINK and ":" not in text and "/chat/" not in text and "/c/" not in text:
                continue
            if regex is NET and not (any(host in flat for host in (".internal", ".local", ".corp", ".lan")) or (digits and text.count(".") >= 3) or text.count(":") >= 5 or text.count("-") >= 5):
                continue
            if regex is NUMBER and session.startswith("all-ears:") and "/transcripts/s/" in text:
                spans = [m.span(2) for m in CITATION.finditer(text) if m.groups() in self.numbered_paths]
                text = NUMBER.sub(lambda m: m.group() if any(a <= m.start() and m.end() <= b for a, b in spans)
                                  else "[redacted number]", text)
                continue
            text = regex.sub(f"[redacted {label}]", text)
        return text
