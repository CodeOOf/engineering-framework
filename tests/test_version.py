"""Exercise release metadata gates through the same command used by CI."""

from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class VersionGateTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "fixture"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(
            ".git", "artifacts", "__pycache__", ".venv", "node_modules"))
        self.version = (self.root / "VERSION").read_text().strip()

    def run_gate(self, tag=None, ref=None):
        command = [sys.executable, "-B", str(self.root / "tools/check.py"),
                   "--root", str(self.root)]
        if tag is not None:
            command += ["--tag", tag]
        environment = os.environ.copy()
        if ref is not None:
            environment["GITHUB_REF"] = ref
        return subprocess.run(command, env=environment, capture_output=True, text=True)

    def test_matching_version_changelog_and_tag_pass(self):
        result = self.run_gate(f"v{self.version}")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_different_tag_is_refused(self):
        result = self.run_gate(f"v{self.version}-different")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not match VERSION", result.stderr)

    def test_github_tag_reference_is_checked_without_flag(self):
        result = self.run_gate(ref=f"refs/tags/v{self.version}-different")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not match VERSION", result.stderr)

    def test_missing_current_changelog_entry_is_refused(self):
        changelog = self.root / "CHANGELOG.md"
        content = changelog.read_text()
        self.assertIn(f"## {self.version}\n", content)
        changelog.write_text(content.replace(f"## {self.version}\n", "## Earlier version\n", 1))
        result = self.run_gate(f"v{self.version}")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("entry for VERSION", result.stderr)


if __name__ == "__main__":
    unittest.main()
