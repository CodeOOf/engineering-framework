"""Meaningful refusal controls for the bounded current-source publication gate."""

from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
from publication import source_findings, text_findings


class PublicationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_personal_and_private_references_are_refused_without_echoing_values(self):
        cases = [
            ("https://github.com/" + "Rexus/codex-" + "guidance", "personal guidance dependency"),
            ("https://github.com/" + "CodeOOf/nord" + "verk/blob/main/file", "private consumer reference"),
            ("https://github.com/" + "Rexus/er" + "on/issues/1", "private consumer reference"),
            ("C:" + "/Users/" + "synthetic-person/project", "personal machine path"),
            ("/mnt/c/" + "Users/" + "synthetic-person/project", "personal machine path"),
            ("/home/" + "synthetic-person/tool", "personal machine path"),
            ("/tmp/" + "tool-run." + "aBc1234/report.json", "retained machine run path"),
            ("ghp_" + "X" * 36, "credential material"),
            ("-----BEGIN " + "PRIVATE KEY-----", "credential material"),
        ]
        for value, reason in cases:
            with self.subTest(reason=reason):
                findings = text_findings("pending.txt", ("safe\n" + value + "\n").encode())
                self.assertEqual(findings, [f"pending.txt:2: {reason}"])
                self.assertNotIn(value, findings[0])

    def test_native_privacy_and_portable_commands_are_allowed(self):
        content = (
            "private part implementation;\n"
            "Keep private inputs outside publication.\n"
            "work=$(mktemp -d)\n"
            "python3 tool.py --report \"$work/report.json\"\n"
            "Use /tmp for disposable data or /home/<user>/ for a placeholder.\n"
            "https://github.com/CodeOOf/engineering-framework\n"
        )
        self.assertEqual(text_findings("Guide.md", content.encode()), [])

    def test_untracked_files_are_inspected(self):
        (self.root / "pending.json").write_text(
            '{"source": "' + "C:" + "/Users/" + 'synthetic-person/input"}')
        self.assertEqual(source_findings(self.root), ["pending.json:1: personal machine path"])

    def test_symlinks_are_refused_without_reading_targets(self):
        with tempfile.TemporaryDirectory() as external:
            target = Path(external) / "secret.txt"
            target.write_bytes(b"do not read")
            (self.root / "linked-file").symlink_to(target)
            (self.root / "linked-folder").symlink_to(external, target_is_directory=True)
            findings = source_findings(self.root)
        self.assertCountEqual(findings, [
            "linked-file: symlinked public source file",
            "linked-folder: symlinked public source directory",
        ])

    def test_local_artifacts_are_excluded_but_root_credentials_are_refused(self):
        (self.root / "artifacts").mkdir()
        (self.root / "artifacts/.env").write_bytes(b"local only")
        (self.root / ".env").write_bytes(b"must not publish")
        self.assertEqual(source_findings(self.root), [".env: restricted public source filename"])

    def test_force_tracked_ignored_content_cannot_bypass_the_guard(self):
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / ".gitignore").write_text("artifacts/\n", encoding="utf-8")
        (self.root / "artifacts").mkdir()
        (self.root / "artifacts/report.txt").write_text("synthetic retained evidence", encoding="utf-8")
        self.assertEqual(source_findings(self.root), [])
        subprocess.run(["git", "-C", str(self.root), "add", "-f", "artifacts/report.txt"], check=True)
        self.assertEqual(source_findings(self.root), [
            "artifacts/report.txt: tracked source in excluded local directory"
        ])

    def test_plain_export_tree_has_no_git_dependency(self):
        (self.root / "README.md").write_text("# Public example\n", encoding="utf-8")
        with patch("publication.subprocess.run", side_effect=AssertionError("Git must not run")):
            self.assertEqual(source_findings(self.root), [])

    def test_git_inventory_failure_is_visible_and_does_not_log_external_output(self):
        (self.root / ".git").mkdir()
        with patch("publication.subprocess.run", side_effect=OSError("synthetic private detail")):
            self.assertEqual(source_findings(self.root), [
                "Git index: unable to verify excluded tracked paths"
            ])


if __name__ == "__main__":
    unittest.main()
