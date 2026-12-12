"""Regression tests for local data staging and the public distribution."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.prepare_data import ROOT, prepare, verify, records
from tools.task_catalog import TASKS


class LocalInputs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = Path(tmp.name)
        self.source = self.env / 'source'
        self.source.mkdir()
        self.dest = self.env / 'inputs'
        self.item = dict(path='data/test.csv', bytes=3, sha256=hashlib.sha256(b'abc').hexdigest())
        self.inventory = {'files': [self.item]}

    def test_import_only_known_bytes(self):
        (self.source / 'renamed').write_bytes(b'abc')
        (self.source / 'unrelated').write_bytes(b'xyz')
        prepare(self.env, self.source, self.inventory)
        verify(self.dest, self.inventory)
        self.assertFalse((self.dest / 'unrelated').exists())
        with self.assertRaises(ValueError):
            prepare(self.env, self.source, self.inventory)
        (self.dest / self.item['path']).write_bytes(b'xyz')
        with self.assertRaises(ValueError):
            verify(self.dest, self.inventory)

    def test_wrong_input_leaves_no_partial_data(self):
        (self.source / 'test.csv').write_bytes(b'xyz')
        with self.assertRaises(ValueError):
            prepare(self.env, self.source, self.inventory)
        self.assertFalse(self.dest.exists())

    def test_unsafe_paths_and_links(self):
        for name in ['data/../bad', '/tmp/example', 'check_environment.py']:
            with self.assertRaises(ValueError):
                records({'files': [dict(self.item, path=name)]})
        (self.dest / 'data').mkdir(parents=True)
        (self.dest / self.item['path']).symlink_to(self.source)
        with self.assertRaises(ValueError):
            verify(self.dest, self.inventory)


class PublicRelease(unittest.TestCase):
    def test_catalog(self):
        with (ROOT / 'docs/data_sources.csv').open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertCountEqual([r['task'] for r in rows], TASKS)
        count = 0
        for row in rows:
            data = json.loads((ROOT / row['inventory']).read_text())
            count += len(data['files'])
            self.assertEqual(row['redistribution'], 'excluded_pending_review')
            self.assertTrue(row['candidate_data_doi'].startswith('https://doi.org/'))
        self.assertEqual(count, 509)

    @unittest.skipUnless((ROOT / '.git').exists(), 'Source archive without Git')
    def test_git_payload(self):
        paths = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
        for path in filter(None, paths):
            p = Path(path)
            self.assertFalse({'inputs', 'data', 'jobs', 'runs', '.secrets', 'private', 'grader', 'outputs'} & set(p.parts), path)
            self.assertNotIn(p.name, {'rubric.json', 'references.lock.json', 'references.json', 'public_context.json', 'public_metadata.json'})
            self.assertFalse(p.name.startswith('.env') or '.zip' in p.name, path)
            self.assertFalse((ROOT / p).is_symlink(), path)
            self.assertIn(p.suffix, {'', '.md', '.txt', '.py', '.json', '.mmd', '.sh', '.toml',
                                     '.lock', '.cff', '.yml', '.csv'}, path)
            if p.suffix == '.csv':
                self.assertIn(path, {'docs/tasks.csv', 'docs/data_sources.csv'})
            if p.parent.name == 'assets':
                self.assertIn(p.name, {'answer_template.json', 'blank_tree.json', 'blank_tree.mmd',
                    'node_types.json', 'check_environment.py', 'validate_submission.py',
                    'data_inventory.json', 'RESEARCH_SETUP.md', 'DATA_GUIDE.txt',
                    'data_dictionary.json', 'variable_dictionary.json'})
