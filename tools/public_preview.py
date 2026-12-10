#!/usr/bin/env python3
"""Copy the selected public candidate into a new local review directory."""

import argparse
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import shutil

from bundle import BundleError, source_file, unique_object
from publication import text_findings


SELECTION = "distribution/public-files.json"
PRIVATE_ROOTS = {"applications", "artifacts", "handoffs", "proposals", "qualification", "roadmap"}
PRIVATE_DOCS = {"docs/establishment.md", "docs/governance.md", "docs/roadmap.md"}
PRIVATE_PARTS = {".env", ".git", "credentials", "secrets", "id_rsa", "id_ed25519"}


def public_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value:
        raise BundleError("public preview paths must be nonempty strings")
    parts = value.split("/")
    if (any(part in {"", ".", ".."} or part.endswith((" ", "."))
            or PureWindowsPath(part).is_reserved() for part in parts)
            or any(character in '<>:"\\|?*' or ord(character) < 32 for character in value)):
        raise BundleError(f"unsafe public preview path: {value!r}")
    path = PurePosixPath(value)
    folded = value.casefold()
    if (parts[0].casefold() in PRIVATE_ROOTS or folded in PRIVATE_DOCS
            or folded.startswith(("docs/releases/", "docs/research/"))
            or any(part in PRIVATE_PARTS or part.startswith(".env.") for part in folded.split("/"))
            or path.suffix.casefold() in {".pem", ".key", ".pfx", ".p12"}):
        raise BundleError(f"restricted public preview path: {value}")
    return path


def load_public_files(root: Path) -> dict[PurePosixPath, Path]:
    """Read and validate the source-to-destination file selection."""
    root = root.resolve(strict=True)
    selection = source_file(root, SELECTION)
    spec = json.loads(selection.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if (not isinstance(spec, dict) or set(spec) != {"schema", "files"}
            or type(spec["schema"]) is not int or spec["schema"] != 1
            or not isinstance(spec["files"], dict) or not spec["files"]):
        raise BundleError("public preview selection must contain schema 1 and a nonempty files mapping")

    selected = {}
    files = set()
    folders = {}
    for source, target in spec["files"].items():
        public_path(source)
        destination = public_path(target)
        file_key = target.casefold()
        if file_key in files or file_key in folders:
            raise BundleError(f"conflicting public preview destination: {target}")
        files.add(file_key)
        for folder in destination.parents:
            folder_key = str(folder).casefold()
            if folder_key in files or folders.setdefault(folder_key, folder) != folder:
                raise BundleError(f"conflicting public preview folder: {folder}")
        selected[destination] = source_file(root, source)
    if not {PurePosixPath(name) for name in ("LICENSE", "RIGHTS.md", "THIRD_PARTY_NOTICES.md")}.issubset(selected):
        raise BundleError("public selection requires LICENSE, RIGHTS.md and THIRD_PARTY_NOTICES.md")
    return selected


def build_preview(root: Path, output: Path) -> int:
    """Copy the validated selection without replacing an existing path."""
    output = output.absolute()
    if any(part.casefold() in {"..", ".git"} for part in output.parts):
        raise BundleError(f"unsafe public preview destination: {output}")
    if any(path.is_symlink() for path in (output, *output.parents)):
        raise BundleError(f"symlinked public preview destination: {output}")
    if output.exists():
        raise BundleError(f"public preview destination already exists: {output}")

    selected = load_public_files(root)
    payloads = {target: source.read_bytes() for target, source in selected.items()}
    for target, data in payloads.items():
        findings = text_findings(target.as_posix(), data)
        if findings:
            raise BundleError(findings[0])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.mkdir()
    try:
        for path, data in payloads.items():
            target = output / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as handle:
                handle.write(data)
    except (OSError, KeyboardInterrupt):
        shutil.rmtree(output)
        raise
    return len(payloads)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new local directory for the files under review")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    try:
        count = build_preview(root, args.output)
    except (BundleError, OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.exit(1, f"public preview: {error}\n")
    print(f"Created local public preview at {args.output} ({count} files) for owner review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
