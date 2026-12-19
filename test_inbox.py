"""Offline regression tests using a disposable library."""

import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class InboxTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("inbox.py", "gallery.py"):
            shutil.copy(Path(__file__).with_name(name), self.root)
        self.cli("recent")
        self.db = sqlite3.connect(self.root / "index.db")
        self.addCleanup(self.db.close)
        self.source = self.root / "demo.mp4"
        self.source.touch()
        import hashlib

        self.key = hashlib.sha256(
            (str(self.source) + str(self.source.stat().st_mtime_ns)).encode()
        ).hexdigest()[:12]
        self.db.execute(
            "INSERT INTO clips VALUES(?,?,?,?,?)",
            (
                self.key,
                1,
                "id | today | demo.mp4 | {}",
                "header\ndata\n<script>alert(1)</script>",
                "Frame: GitHub",
            ),
        )
        self.db.commit()

    def cli(self, *args):
        return subprocess.check_output(
            [sys.executable, "inbox.py", *args],
            cwd=self.root,
            env=dict(os.environ, HOME=str(self.root)),
            text=True,
        )

    def test_ocr_search(self):
        self.assertIn("demo.mp4", self.cli("recent", "github"))
        self.assertEqual("", self.cli("recent", "unknown"))

    def test_cached_import(self):
        self.cli("add", str(self.source))
        self.assertFalse((self.root / self.key).exists())
        self.assertEqual(1, len(self.cli("all").splitlines()))

    def test_gallery_escapes_untrusted_text(self):
        folder = self.root / self.key
        folder.mkdir()
        (folder / "original.mp4").touch()
        subprocess.run(
            [
                sys.executable,
                "-c",
                "import gallery,sqlite3; gallery.render(sqlite3.connect('index.db'))",
            ],
            cwd=self.root,
            check=True,
        )
        page = (self.root / "gallery.html").read_text()
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>alert", page)
