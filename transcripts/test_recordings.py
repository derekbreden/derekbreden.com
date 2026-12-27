"""Only recordings paired with a publishable question reach the player and ZIP."""
from contextlib import closing
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recordings
import build
from publication import Publication


class Clips(unittest.TestCase):
    def test_only_indexed_links_and_complete_questions_survive(self):
        with TemporaryDirectory() as temp, closing(sqlite3.connect(Path(temp)/'db')) as db:
            directory = Path(temp)
            db.execute('CREATE TABLE turns(id INTEGER PRIMARY KEY,session_id,seq,runtime,role,origin,text)')
            urls = [recordings.store(b'0000ftypM4A sample ' + bytes([i]), directory) for i in range(6)]
            def add(i, origin, text, url, session='all-ears'):
                db.execute('INSERT INTO turns VALUES(NULL,?,1,?,"user",?,?)', (i,session,origin,text))
                db.execute('INSERT INTO turns VALUES(NULL,?,2,?,"user","recording",?)', (i,session,url))
            add(0,'guest','Why did her head tilt?',urls[0])
            add(1,'guest','My phone is [redacted number]',urls[1])
            add(2,'test_question','What does visors mean?',urls[2])
            add(3,'test_question','[private passage]',urls[3])
            add(4,'guest','Other app',urls[4],'codex')
            add(5,'source','Not a question',urls[5])
            add(6,'guest','Filename injection',recordings.BASE+'../file')
            add(7,'test_question','Same words',urls[2])
            recordings.select(db, directory)
            db.commit()
            self.assertEqual(recordings.listed(directory/'db'),sorted(Path(urls[i]).name for i in (0,2)))
            self.assertEqual(db.execute("SELECT count(*) FROM turns WHERE text='[recording withheld]'").fetchone()[0],4)
            name = Path(urls[0]).name
            (directory/name).write_bytes(b'0000ftypM4A changed')
            self.assertRaises(ValueError, recordings.read, name, directory)
            self.assertRaises(ValueError, recordings.read, '../'+name, directory)
            self.assertRaises(ValueError, recordings.store, b'invalid', directory)

    def test_a_failure_cannot_announce_a_missing_recording(self):
        with TemporaryDirectory() as temp, patch.dict('os.environ', DOOR_R2_TOKEN='test'), \
             patch.object(build, '_cf_token_id', return_value='test'), \
             patch.object(build, '_r2_request') as put, patch.object(recordings, 'read', return_value=b'clip'):
            zst = Path(temp)/'latest.db.zst'
            zst.write_bytes(b'data')
            put.side_effect = [(404,b''),(500,b'')]
            with self.assertRaises(RuntimeError):
                build.upload_to_r2(zst, {}, audio=('a'*32+'.m4a',))
            self.assertEqual(len(put.call_args_list), 2)
            self.assertEqual(put.call_args.kwargs['content_type'], 'audio/mp4')
            put.reset_mock()
            put.side_effect = [(200,b''),(200,b''),(200,b'')]
            build.upload_to_r2(zst, {}, audio=('a'*32+'.m4a',))
            self.assertEqual([c.args[0] for c in put.call_args_list], ['HEAD','PUT','PUT'])
            self.assertTrue(put.call_args.args[3].endswith('manifest.json'))

    def test_trial_counts_and_known_permalinks_are_not_addresses_or_phone_numbers(self):
        p = Publication()
        sid = 'abcdef-9680-7252-8579-1066abcdef'
        p.numbered_paths.add(('codex',sid))
        text = f'13 out of 13 with both parts in place [see](https://derekbreden.com/transcripts/s/codex/{sid}#turn-25)'
        self.assertEqual(p.clean(text, 'all-ears:one'), text)
        for t in ('4122 Stone Park Ave.', '202-555-0198', text.replace('codex','other'),text.replace('.com/','.org/')):
            self.assertIn('[redacted', p.clean(t, 'all-ears:one'))
