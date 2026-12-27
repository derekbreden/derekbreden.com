"""The All Ears recordings referenced by the public dialogue, never a directory export."""
from contextlib import closing
import hashlib
import os
from pathlib import Path
import re
import sqlite3
import tempfile

DIRECTORY = Path.home() / '.local/share/transcript-publish/audio'
BASE = 'https://derekbreden.com/transcripts/audio/'
NAME = re.compile(r'[a-p]{32}\.m4a')
MAX_SIZE = 12 << 20


def filename(data):
    # A run of digits in a hex digest can look like a phone number to the scrubber.
    digest = hashlib.sha256(data).hexdigest()[:32]
    return digest.translate(str.maketrans('0123456789abcdef', 'abcdefghijklmnop')) + '.m4a'


def store(data, directory=DIRECTORY):
    if not 12 < len(data) <= MAX_SIZE or data[4:8] != b'ftyp':
        raise ValueError('Not an M4A recording')
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    name = filename(data)
    with tempfile.NamedTemporaryFile(dir=directory, delete=False) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, directory / name)
    return BASE + name


def read(name, directory=DIRECTORY):
    if not NAME.fullmatch(name):
        raise ValueError('Unexpected recording name')
    path = directory / name
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_SIZE:
        raise ValueError('Missing or invalid recording')
    audio = path.read_bytes()
    if audio[4:8] != b'ftyp' or filename(audio) != name:
        raise ValueError('Recording changed')
    return audio


def allowed(text):
    # An unedited recording could say the very thing withheld from its transcript.
    return bool(text) and not re.search(r'\[(?:redacted|private|attachment)\b', text, re.I)


def select(db, directory=DIRECTORY):
    db.execute('CREATE TABLE recordings(filename TEXT PRIMARY KEY)')
    rows = db.execute("""
        SELECT a.id, a.text, q.text FROM turns AS a
        LEFT JOIN turns AS q ON q.session_id=a.session_id AND q.seq=a.seq-1
            AND q.origin IN ('guest','test_question','test_input','untranscribed')
        WHERE a.runtime='all-ears' AND a.origin='recording' AND a.role='user'
    """).fetchall()
    for tid, url, question in rows:
        name = url.removeprefix(BASE)
        if not url.startswith(BASE) or not NAME.fullmatch(name) or not allowed(question):
            db.execute("UPDATE turns SET text='[recording withheld]' WHERE id=?", (tid,))
            continue
        read(name, directory)
        db.execute('INSERT OR IGNORE INTO recordings VALUES (?)', (name,))


def listed(database):
    with closing(sqlite3.connect(f'file:{database}?mode=ro', uri=True)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='recordings'").fetchone():
            return []
        return [row[0] for row in db.execute('SELECT filename FROM recordings ORDER BY filename')]
