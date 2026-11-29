"""Verify the same portable checks on a fresh scaffold and an adopted history."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_producer_tracking as tracking
import okf_repository_bootstrap as bootstrap


class ProducerTrackingTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        bootstrap.apply_scaffold(self.root, list(bootstrap.FILES))
        self.manifest = json.loads((self.root / tracking.MANIFEST).read_text())

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(text.encode())

    def save(self):
        self.write(tracking.MANIFEST, json.dumps(self.manifest))

    def history(self):
        first = "# Changelog\r\n\r\n## Checked\r\n\r\n[Source][ref]\r\n\r\n[ref]: source/README.md\r\n\r\n"
        second = "## Checked\n\n![Table](table.png) and [first check](CHANGELOG.md#checked).\n\n## One — two\n\nA decision."
        self.write("table.png", "fixture")
        self.write("CHANGELOG.2026-01.md", first)
        moved = second.replace("table.png", "../table.png").replace("CHANGELOG.md#", "../CHANGELOG.md#")
        marker = '<a name="decision"></a>\n\n'
        self.write("history/part-02.md", moved.replace("## One", marker + "## One"))
        self.write("CHANGELOG.md", """# Changelog

[Original introduction](CHANGELOG.2026-01.md#changelog)

- <a name="checked"></a>[First check](CHANGELOG.2026-01.md#checked)
- <a name="checked-1"></a>[Second check](history/part-02.md#checked)
- <a name="one--two"></a>[Decision](history/part-02.md#decision)
""")
        self.manifest["history"] = [{
            "index": "CHANGELOG.md", "sha256": hashlib.sha256((first + second).encode()).hexdigest(),
            "parts": ["CHANGELOG.2026-01.md", {"path": "history/part-02.md", "markers": ["decision"], "rebased": {
                "../table.png": "table.png", "../CHANGELOG.md#checked": "CHANGELOG.md#checked",
            }}],
        }]
        self.save()

    def test_starter_and_copied_checker_work_without_explorer(self):
        run = subprocess.run(
            ["uv", "run", "--locked", "--offline", "--python", sys.executable,
             "--script", "scripts/check_producer_tracking.py"],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        workflow = (self.root / ".github/workflows/okf-ci.yml.disabled").read_text()
        self.assertIn(bootstrap.TRACKING_COMMAND, workflow)
        contract = json.loads((self.root / "okf.publication.json").read_text())
        self.assertIn(bootstrap.TRACKING_COMMAND, [c["command"] for c in contract["tooling"]["commands"]])

    def test_reconstructs_ordered_history_with_duplicate_headings_crlf_and_rebased_links(self):
        self.history()
        tracking.check(self.root)
        path = self.root / "history/part-02.md"
        path.write_bytes(path.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            tracking.check(self.root)

    def test_existing_but_wrong_section_fails(self):
        self.history()
        path = self.root / "CHANGELOG.md"
        path.write_text(path.read_text().replace("part-02.md#checked", "part-02.md#decision"))
        with self.assertRaisesRegex(ValueError, "expected a link"):
            tracking.check(self.root)

    def test_link_retargeted_to_an_existing_asset_fails_even_if_reconstruction_passes(self):
        self.history()
        path = self.root / "history/part-02.md"
        path.write_text(path.read_text().replace("../table.png", "../another.png"))
        self.write("another.png", "different")
        links = self.manifest["history"][0]["parts"][1]["rebased"]
        links["../another.png"] = links.pop("../table.png")
        self.save()
        with self.assertRaisesRegex(ValueError, "changed a historical link"):
            tracking.check(self.root)

    def commit(self):
        def git(*args):
            return subprocess.check_output(["git", "-C", str(self.root), *args], text=True)
        git("init", "-q")
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "Record fixture")
        return git("rev-parse", "HEAD").strip()

    def test_pull_request_base_binds_original_bytes_and_keeps_reviewed_pins(self):
        old = (self.root / "CHANGELOG.md").read_bytes()
        base = self.commit()
        (self.root / "changes.2026.md").write_bytes(old)
        self.write("CHANGELOG.md", "# Changelog\n\n[History](changes.2026.md#changelog)\n\n"
                   '<a name="unreleased"></a>[Unreleased](changes.2026.md#unreleased)\n')
        entry = {"index": "CHANGELOG.md", "sha256": hashlib.sha256(old).hexdigest(), "parts": ["changes.2026.md"]}
        self.manifest["history"] = [entry]
        self.save()
        tracking.check(self.root, base)
        reviewed = self.commit()
        self.manifest["history"] = []
        self.save()
        with self.assertRaisesRegex(ValueError, "previously accepted history"):
            tracking.check(self.root, reviewed)
        changed = old + b"A later addition.\n"
        (self.root / "changes.2026.md").write_bytes(changed)
        entry["sha256"] = hashlib.sha256(changed).hexdigest()
        self.manifest["history"] = [entry]
        self.save()
        with self.assertRaisesRegex(ValueError, "does not match the original"):
            tracking.check(self.root, base)

    def test_pull_request_base_rejects_dropped_bookmark_on_active_index(self):
        base = self.commit()
        self.write("REPOSITORY_STATUS.md", "# Current work\n")
        with self.assertRaisesRegex(ValueError, "lost existing github bookmarks"):
            tracking.check(self.root, base)

    def test_first_adoption_cannot_discard_an_oversized_original(self):
        (self.root / tracking.MANIFEST).unlink()
        self.write("REPOSITORY_STATUS.md", "# Decisions\n\n" + "history " * 700)
        base = self.commit()
        self.save()
        self.write("REPOSITORY_STATUS.md", "# Decisions\n\nCurrent decision.\n")
        with self.assertRaisesRegex(ValueError, "original oversized page"):
            tracking.check(self.root, base)

    def test_split_reference_definition_cannot_silently_drop_a_link(self):
        first, second = "# Title\n\n[Evidence][ref]\n\n", "[ref]: table.png\n"
        self.write("part-a.md", first)
        self.write("part-b.md", second)
        self.write("table.png", "fixture")
        self.write("CHANGELOG.md", "# Title\n\n[First](part-a.md#title) · [Second](part-b.md)\n")
        self.manifest["history"] = [{"index": "CHANGELOG.md", "sha256": hashlib.sha256(
            (first + second).encode()).hexdigest(), "parts": ["part-a.md", "part-b.md"]}]
        self.save()
        with self.assertRaisesRegex(ValueError, "historical link"):
            tracking.check(self.root)

    def test_pinned_section_is_bounded_and_its_full_bytes_are_frozen(self):
        text = "# Research\n\n## Trial\n\nOne decision.\n\n## Earlier work\n\n" + "word " * 1800
        self.write("research.md", text)
        self.manifest["pinned"] = [{"path": "research.md", "sha256": hashlib.sha256(text.encode()).hexdigest()}]
        self.save()
        self.write("REPOSITORY_STATUS.md", "[Trial](research.md#trial)\n")
        tracking.check(self.root)
        self.write("REPOSITORY_STATUS.md", "[Earlier work](research.md#earlier-work)\n")
        with self.assertRaisesRegex(ValueError, "reading budget"):
            tracking.check(self.root)
        self.write("research.md", text + "edit")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            tracking.check(self.root)

    def test_route_includes_handover_and_markdown_detail(self):
        self.write("docs/resume-work.md", "hub " * 400 + "[Status](../REPOSITORY_STATUS.md) [Changes](../CHANGELOG.md)")
        self.write("REPOSITORY_STATUS.md", "decision " * 400 + "[Record](detail.md)")
        self.write("detail.md", "evidence " * 710)
        with self.assertRaisesRegex(ValueError, "resume-work.md -> REPOSITORY_STATUS.md -> detail.md"):
            tracking.check(self.root)

    def test_index_word_and_byte_limits_and_broken_links(self):
        for text, reason in (("word " * 601, "reading budget"), ("x" * 25000, "reading budget"),
                             ("[missing](not-here.md)", "missing target"),
                             ("[missing](CHANGELOG.md#absent)", "broken bookmark")):
            with self.subTest(reason=reason):
                self.write("REPOSITORY_STATUS.md", text)
                with self.assertRaisesRegex(ValueError, reason):
                    tracking.check(self.root)

    def test_rejects_targets_outside_the_repository(self):
        (self.root / "outside").symlink_to(self.root.parent, target_is_directory=True)
        self.write("REPOSITORY_STATUS.md", "[External file](outside/private.md)")
        with self.assertRaisesRegex(ValueError, "leaves the producer"):
            tracking.check(self.root)

    def test_adoption_checks_data_with_trusted_code(self):
        # Existing files remain producer-owned even if the local checker differs.
        script = self.root / "scripts/check_producer_tracking.py"
        script.write_text("raise SystemExit('the adoption check executed producer code')")
        errors, report = bootstrap.check_adoption(self.root, "okf", with_tracking=True)
        self.assertEqual(errors, [])
        self.assertEqual(report["tracking_context"], "passed")
        self.write("REPOSITORY_STATUS.md", "[missing](missing.md)")
        errors, report = bootstrap.check_adoption(self.root, "okf", with_tracking=True)
        self.assertEqual(report["tracking_context"], "failed")
        self.assertIn("missing target", errors[0])
