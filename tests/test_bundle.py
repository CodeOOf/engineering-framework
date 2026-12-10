"""Export contract checks using isolated repositories with synthetic contents."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tarfile
import tempfile
import sys
import unittest


sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
SPEC = importlib.util.spec_from_file_location("framework_bundle", Path(__file__).parents[1] / "tools/bundle.py")
bundle = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bundle)
COMMIT = "a" * 40


class BundleTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "source"
        (self.root / "distribution").mkdir(parents=True)
        (self.root / "docs").mkdir()
        (self.root / "docs/core.md").write_bytes(b"synthetic guidance\n")
        self.legal = {name: (name + " synthetic notice\n").encode() for name in
                      ("LICENSE", "RIGHTS.md", "THIRD_PARTY_NOTICES.md")}
        for name, data in self.legal.items():
            (self.root / name).write_bytes(data)
        self.set_files([*self.legal, "docs/core.md"])

    def set_files(self, files):
        (self.root / "distribution/files.json").write_text(
            json.dumps({"schema": 1, "files": files}), encoding="utf-8")

    def export(self, filename="candidate.tar", revision=COMMIT, version="v0.2.0-dev"):
        output = Path(self.temporary.name) / filename
        result = bundle.build_bundle(self.root, revision, version, output)
        return output, result

    def test_deterministic_tar_and_manifest_match_payload(self):
        (self.root / "unlisted-secret.txt").write_bytes(b"must not be exported")
        first, manifest = self.export("first.tar")
        second, _ = self.export("second.tar")
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with tarfile.open(first) as archive:
            self.assertEqual(archive.getnames(), ["manifest.json", *sorted(self.legal), "docs/core.md"])
            stored = json.load(archive.extractfile("manifest.json"))
            payload = archive.extractfile("docs/core.md").read()
            self.assertEqual(stored, manifest)
            self.assertEqual(stored["source"]["commit"], COMMIT)
            self.assertEqual(stored["schema"], 2)
            self.assertEqual(stored["visibility"], "public")
            self.assertTrue(stored["public_redistribution_grant"])
            self.assertEqual(stored["license"]["spdx"], "MIT")
            self.assertEqual(stored["files"], [
                {"path": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
                for name, data in sorted({**self.legal, "docs/core.md": payload}.items())
            ])
            self.assertTrue(all(m.mtime == 0 and m.uid == 0 and m.mode == 0o644 for m in archive))

    def test_changed_input_changes_hash_and_archive(self):
        first, previous = self.export("first.tar")
        (self.root / "docs/core.md").write_bytes(b"reviewed new guidance\n")
        second, current = self.export("second.tar")
        self.assertNotEqual(first.read_bytes(), second.read_bytes())
        self.assertNotEqual(previous["files"][-1]["sha256"], current["files"][-1]["sha256"])

    def test_invalid_paths_and_private_material_are_refused(self):
        for path in ["../outside", "/etc/passwd", "docs/../core.md", "docs//core.md",
                     "docs\\core.md", "C:/outside", "manifest.json", "docs/research/private.md",
                     "docs/establishment.md", ".git/config", "qualification/report.json", ".env", "inputs/.env.local", "signing.key"]:
            with self.subTest(path=path):
                self.set_files([path])
                with self.assertRaises((bundle.BundleError, OSError)):
                    self.export()
                self.assertFalse((Path(self.temporary.name) / "candidate.tar").exists())

    def test_duplicate_paths_and_nonfile_are_refused(self):
        for files in [["docs/core.md", "docs/core.md"], ["docs"]]:
            with self.subTest(files=files):
                self.set_files(files)
                with self.assertRaises(bundle.BundleError):
                    self.export()

    def test_symlink_file_and_parent_are_refused(self):
        outside = Path(self.temporary.name) / "outside"
        outside.mkdir()
        (outside / "data.md").write_bytes(b"private")
        (self.root / "link.md").symlink_to(outside / "data.md")
        (self.root / "linked").symlink_to(outside, target_is_directory=True)
        for path in ["link.md", "linked/data.md"]:
            with self.subTest(path=path):
                self.set_files([path])
                with self.assertRaises(bundle.BundleError):
                    self.export()

    def test_invalid_revision_and_version_are_refused(self):
        for revision in ["main", "a" * 39, "g" * 40, "a" * 40 + "\n"]:
            with self.subTest(revision=revision), self.assertRaises(bundle.BundleError):
                self.export(revision=revision)
        for version in ["0.1.0", "v01.1.0", "v1.0.0-01", "v1.0.0+build", "latest"]:
            with self.subTest(version=version), self.assertRaises(bundle.BundleError):
                self.export(version=version)

    def test_symlinked_output_parent_is_refused(self):
        alias = Path(self.temporary.name) / "output-alias"
        alias.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(bundle.BundleError):
            bundle.build_bundle(self.root, COMMIT, "v0.2.0-dev", alias / "candidate.tar")
        self.assertFalse((self.root / "candidate.tar").exists())

    def test_existing_output_and_input_overwrite_are_refused(self):
        output, _ = self.export()
        expected = output.read_bytes()
        with self.assertRaises(bundle.BundleError):
            self.export()
        self.assertEqual(output.read_bytes(), expected)
        source = self.root / "docs/core.md"
        with self.assertRaises(bundle.BundleError):
            bundle.build_bundle(self.root, COMMIT, "v0.1.0", source)
        self.assertEqual(source.read_bytes(), b"synthetic guidance\n")

    def test_missing_source_and_duplicate_json_key_are_refused(self):
        self.set_files(["missing.md"])
        with self.assertRaises(OSError):
            self.export()
        (self.root / "distribution/files.json").write_text(
            '{"schema": 1, "schema": 1, "files": ["docs/core.md"]}', encoding="utf-8")
        with self.assertRaises(bundle.BundleError):
            self.export()

    def test_public_bundle_requires_all_legal_files(self):
        self.set_files(["docs/core.md"])
        with self.assertRaisesRegex(bundle.BundleError, "requires LICENSE"):
            self.export()
        self.assertFalse((Path(self.temporary.name) / "candidate.tar").exists())

    def test_leaking_selected_content_is_refused_before_output(self):
        (self.root / "docs/core.md").write_text(
            "https://github.com/" + "Rexus/codex-" + "guidance", encoding="utf-8")
        with self.assertRaisesRegex(bundle.BundleError, "personal guidance"):
            self.export()
        self.assertFalse((Path(self.temporary.name) / "candidate.tar").exists())

    def test_historical_version_label_is_not_recreated_with_current_grant(self):
        with self.assertRaisesRegex(bundle.BundleError, "historical release tool"):
            self.export(version="v0.1.0")


if __name__ == "__main__":
    unittest.main()
