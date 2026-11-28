"""Regressions for frozen archive reconstruction and bounded tracking routes."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_tracking_context as tracking


class TrackingContextTest(unittest.TestCase):
    def test_real_pilot_and_negative_controls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            shutil.copytree(ROOT / "docs/history", root / "docs/history")
            shutil.copytree(ROOT / "docs/walkthrough-register", root / "docs/walkthrough-register")
            (root / "registry").mkdir()
            shutil.copyfile(ROOT / "registry/walkthrough-register.json", root / "registry/walkthrough-register.json")
            for index in [*tracking.HISTORY, Path("docs/walkthrough-register.md")]:
                shutil.copyfile(ROOT / index, root / index)
            self.assertEqual([], tracking.check(root))
            index = root / "docs/feature-status.md"
            original = index.read_text()
            index.write_text(original.replace("#rem-04)", "#missing)") + " extra" * 601)
            errors = "\n".join(tracking.check(root))
            self.assertIn("broken bookmark", errors)
            self.assertIn("REM identifier", errors)
            self.assertIn("index has", errors)
            index.write_text(original)
            archive = root / "docs/history/features/2026/part-01.md"
            archive.write_text(archive.read_text().replace("597 Python", "600 Python"))
            self.assertIn("differs from the original", "\n".join(tracking.check(root)))

    def test_renderer_accepts_only_inert_named_bookmarks(self):
        renderer = tracking.published_markdown_renderer()
        rendered = renderer.render('<a name="old--id"></a>[Detail](part.md)')
        self.assertIn('<a id="old--id"></a><a id="old-id"></a>', rendered)
        malformed = renderer.render('<a name="first" title="second"></a>')
        self.assertIn("&lt;a", malformed)
        self.assertNotIn('<a id=', malformed)
