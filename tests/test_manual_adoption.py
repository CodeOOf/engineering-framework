"""Check the manual reference snapshot with real selected guidance in a synthetic project."""

from pathlib import Path
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "tools"))
from bundle import load_files
from check import check_documents


class ManualAdoptionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name).resolve()
        self.snapshot = self.project / ".engineering/framework"
        self.payloads = {name: path.read_bytes() for name, path in load_files(SOURCE)}
        for name, data in self.payloads.items():
            target = self.snapshot / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        record = self.project / "docs/framework-adoption.md"
        record.parent.mkdir()
        record.write_bytes(self.payloads["templates/adoption.md"])
        references = ["docs/framework-adoption.md", *[
            ".engineering/framework/" + name for name in sorted(self.payloads)
            if name.endswith(".md")
        ]]
        (self.project / "README.md").write_text(
            "# Synthetic adopted reference snapshot\n\n" +
            "\n".join(f"- [{name}]({name})" for name in references) + "\n",
            encoding="utf-8")

    def findings(self):
        errors = []
        check_documents(self.project, sorted(self.project.rglob("*.md")), errors.append)
        return errors

    def test_complete_reference_snapshot_preserves_project_navigation(self):
        self.assertEqual(self.findings(), [])
        self.assertEqual(
            {path.relative_to(self.snapshot).as_posix(): path.read_bytes()
             for path in self.snapshot.rglob("*") if path.is_file()},
            self.payloads,
        )
        # Copied references do not activate project agents or GitHub integration.
        self.assertFalse((self.project / ".agents").exists())
        self.assertFalse((self.project / ".github").exists())
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_missing_support_guide_is_detected_on_its_real_consumer(self):
        for missing, consumer in (("profiles/systems.md", "docs/core.md"),
                                  ("docs/pilots.md", "profiles/software.md")):
            with self.subTest(missing=missing):
                target = self.snapshot / missing
                target.unlink()
                try:
                    errors = self.findings()
                    self.assertTrue(any(
                        error.startswith(".engineering/framework/" + consumer + ": missing link target:")
                        and Path(missing).name in error for error in errors
                    ), errors)
                finally:
                    target.write_bytes(self.payloads[missing])


if __name__ == "__main__":
    unittest.main()
