"""Offline tests. All file contents here are synthetic."""
import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from tools import setup
from tools.prepare_data import prepare, verify


class Reconstruction(unittest.TestCase):
    def test_download_is_pinned(self):
        with tempfile.TemporaryDirectory() as tmp:
            item = dict(
                url="https://zenodo.org/api/records/test", bytes=4, sha256="0" * 64
            )
            with patch.dict(setup.SOURCES, example=item), patch(
                "urllib.request.urlopen", return_value=io.BytesIO(b"xxxx")
            ):
                with self.assertRaisesRegex(ValueError, "changed"):
                    setup.download("example", Path(tmp) / "source.zip")

    def test_zip_members_never_control_output_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            archive = base / "example.zip"
            with ZipFile(archive, "w") as z:
                z.writestr("../../outside.csv", b"abc")
                z.writestr("script.py", b"raise RuntimeError")
            work = base / "scratch"
            work.mkdir()
            data = {
                "files": [
                    dict(
                        path="data/target.csv",
                        bytes=3,
                        sha256=hashlib.sha256(b"abc").hexdigest(),
                    )
                ]
            }
            setup.collect(archive, work, data, "test")
            prepare(base, work, data)
            verify(base / "inputs", data)
            self.assertEqual((base / "inputs/data/target.csv").read_bytes(), b"abc")
            self.assertFalse((base / "outside.csv").exists())
