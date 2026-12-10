"""Exercise the local preview with synthetic selected and private inputs."""

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
from public_preview import BundleError, build_preview


class PublicPreviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        parent = Path(temporary.name)
        self.root = parent / "source"
        self.output = parent / "artifacts/preview"
        self.sources = {
            "distribution/public/README.md.in": b"# Public preview\n",
            "docs/core.md": b"# Shared guidance\n",
            "LICENSE": b"synthetic MIT license\n",
            "RIGHTS.md": b"# Synthetic rights\n",
            "THIRD_PARTY_NOTICES.md": b"# Synthetic notices\n",
            "docs/research/private.md": b"# Private research\n",
            ".git/config": b"[core]\n",
        }
        for path, data in self.sources.items():
            file = self.root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
        self.write_selection({"distribution/public/README.md.in": "README.md", "docs/core.md": "docs/core.md"})

    def write_selection(self, files):
        files = {**{name: name for name in ("LICENSE", "RIGHTS.md", "THIRD_PARTY_NOTICES.md")}, **files}
        (self.root / "distribution/public-files.json").write_text(
            json.dumps({"schema": 1, "files": files}), encoding="utf-8")

    def test_preview_copies_only_selected_bytes_to_the_mapped_paths(self):
        self.assertEqual(build_preview(self.root, self.output), 5)
        self.assertEqual(
            {path.relative_to(self.output).as_posix(): path.read_bytes()
             for path in self.output.rglob("*") if path.is_file()},
            {"README.md": self.sources["distribution/public/README.md.in"], "docs/core.md": self.sources["docs/core.md"],
             **{name: self.sources[name] for name in ("LICENSE", "RIGHTS.md", "THIRD_PARTY_NOTICES.md")}},
        )

    def test_existing_destination_is_unchanged(self):
        self.output.mkdir(parents=True)
        previous = self.output / "existing.md"
        previous.write_bytes(b"keep")
        with self.assertRaises(BundleError):
            build_preview(self.root, self.output)
        self.assertEqual(list(self.output.iterdir()), [previous])
        self.assertEqual(previous.read_bytes(), b"keep")

    def test_unsafe_and_conflicting_selection_fails_before_output(self):
        for files in [
            {"docs/research/private.md": "README.md"},
            {".git/config": "config"},
            {"docs/core.md": "../preview.md"},
            {"docs/core.md": "C:/preview.md"},
            {"docs/core.md": "docs/con.txt"},
            {"docs/core.md": ".git/config"},
            {"docs/core.md": "Docs", "distribution/public/README.md.in": "docs/README.md"},
            {"docs/core.md": "README.md", "distribution/public/README.md.in": "readme.md"},
        ]:
            with self.subTest(files=files), self.assertRaises(BundleError):
                self.write_selection(files)
                build_preview(self.root, self.output)
            self.assertFalse(self.output.parent.exists())

    def test_missing_and_symlinked_source_fail_before_output(self):
        (self.root / "alias.md").symlink_to(self.root / "docs/core.md")
        for name in ("alias.md", "missing.md"):
            with self.subTest(name=name):
                self.write_selection({name: "README.md"})
                with self.assertRaises((BundleError, OSError)):
                    build_preview(self.root, self.output)
                self.assertFalse(self.output.exists())

    def test_symlinked_output_parent_is_refused(self):
        self.output.parent.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(BundleError):
            build_preview(self.root, self.output)
        self.assertFalse((self.root / self.output.name).exists())

    def test_failed_write_leaves_no_partial_preview(self):
        original_open = Path.open

        def fail_second_write(path, mode="r", *args, **kwargs):
            if path.name == "core.md" and mode == "xb":
                raise OSError("synthetic write failure")
            return original_open(path, mode, *args, **kwargs)

        with patch.object(Path, "open", fail_second_write), self.assertRaisesRegex(OSError, "synthetic write failure"):
            build_preview(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_missing_legal_file_is_refused_before_output(self):
        (self.root / "distribution/public-files.json").write_text(
            json.dumps({"schema": 1, "files": {"docs/core.md": "README.md"}}), encoding="utf-8")
        with self.assertRaisesRegex(BundleError, "requires LICENSE"):
            build_preview(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_leaking_selected_content_is_refused_before_output(self):
        (self.root / "docs/core.md").write_text(
            "C:" + "/Users/" + "synthetic-person/project", encoding="utf-8")
        with self.assertRaisesRegex(BundleError, "personal machine"):
            build_preview(self.root, self.output)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
