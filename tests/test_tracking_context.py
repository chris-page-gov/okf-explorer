"""Regressions for frozen archive reconstruction and bounded tracking routes."""

import shutil
import sys
import tempfile
import unittest
from urllib.parse import urlsplit
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_tracking_context as tracking
from build_site import markdown_link_hrefs


class TrackingContextTest(unittest.TestCase):
    def test_real_pilot_and_negative_controls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            shutil.copytree(ROOT / "docs/history", root / "docs/history")
            shutil.copytree(ROOT / "docs/walkthrough-register", root / "docs/walkthrough-register")
            (root / "registry").mkdir()
            shutil.copyfile(ROOT / "registry/walkthrough-register.json", root / "registry/walkthrough-register.json")
            for index, (group, _) in tracking.RESUME_HISTORY.items():
                directory = index.parent / "history" / group
                if not (root / directory).exists():
                    shutil.copytree(ROOT / directory, root / directory)
            indexes = [*tracking.HISTORY, Path("docs/walkthrough-register.md"),
                       *tracking.RESUME_HISTORY, tracking.RESUME, *tracking.FROZEN_HANDOVERS]
            files = set(indexes)
            for index in indexes:
                for href in markdown_link_hrefs(ROOT / index):
                    url = urlsplit(href)
                    if url.path and not url.scheme and not url.netloc:
                        target = (ROOT / index.parent / url.path).resolve()
                        if target.is_file() and target.is_relative_to(ROOT):
                            files.add(target.relative_to(ROOT))
            for path in files:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, root / path)
            self.assertEqual([], tracking.check(root))
            procedure = root / "docs/dependency-maintenance.md"
            before = procedure.read_text()
            procedure.write_text(before.replace('name="playwright-update-deferred--11-november-2026"',
                                                'name="obsolete-browser-note"'))
            self.assertIn("missing original route", "\n".join(tracking.check(root)))
            procedure.write_text(before)
            # The hub, index and detail must fit even when either pair fits alone.
            estate = root / "docs/okf-estate-standardisation-tracker.md"
            before = estate.read_text()
            estate.write_text(before + " update" * 300)
            errors = "\n".join(tracking.check(root))
            self.assertIn("estate-standardisation-tracker.md ->", errors)
            self.assertNotIn("index has", errors)
            estate.write_text(before)
            history = root / "docs/history/core-migration/2026/part-01.md"
            data = history.read_bytes()
            history.write_bytes(data.replace(b"24 November 2026", b"25 November 2026"))
            self.assertIn("differs from the original at ec16a57b", "\n".join(tracking.check(root)))
            history.write_bytes(data)
            # Removing a relative prefix can change the destination even though
            # reversing the migration still recovers the original source bytes.
            history.write_bytes(data.replace(b"](../../../okf-standards.md)", b"](okf-standards.md)"))
            self.assertIn("resolves to a different destination", "\n".join(tracking.check(root)))
            history.write_bytes(data)
            pinned = root / next(iter(tracking.FROZEN_HANDOVERS))
            data = pinned.read_bytes()
            pinned.write_bytes(data + b"\n")
            self.assertIn("evidence-pinned handover has changed", "\n".join(tracking.check(root)))
            pinned.write_bytes(data)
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
