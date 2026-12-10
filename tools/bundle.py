#!/usr/bin/env python3
"""Export an explicitly selected public v0.2+ candidate; never install into a consumer.

The caller supplies provenance. This tool cannot attest Git cleanliness, commit
authenticity, release approval or redistribution rights.
"""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tarfile
import tempfile

from publication import PRIVATE_NAMES, PRIVATE_SUFFIXES, text_findings


MANIFEST = "manifest.json"
REPOSITORY = "CodeOOf/engineering-framework"
REVISION = re.compile(r"[0-9a-fA-F]{40}\Z")
VERSION = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
                     r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?\Z")


class BundleError(ValueError):
    """The selected inputs or output do not satisfy the export contract."""


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise BundleError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def source_file(root, name):
    if not isinstance(name, str) or not name or "\\" in name or ":" in name or "\0" in name:
        raise BundleError(f"invalid relative source path: {name!r}")
    relative = PurePosixPath(name)
    if relative.is_absolute() or any(p in ("", ".", "..") for p in name.split("/")):
        raise BundleError(f"source path escapes or is not canonical: {name!r}")
    if name.casefold() == MANIFEST:
        raise BundleError("source path collides with the bundle manifest")
    folded = name.casefold()
    if (relative.parts[0].casefold() in {".git", "qualification", "artifacts", "handoffs", "proposals"}
            or folded == "docs/establishment.md"
            or folded.startswith("docs/research/")
            or any(part.casefold() in PRIVATE_NAMES or part.casefold().startswith(".env.")
                   for part in relative.parts)
            or relative.suffix.casefold() in PRIVATE_SUFFIXES):
        raise BundleError(f"research/raw evidence/establishment source is excluded: {name}")
    current = root
    for component in relative.parts:
        current = current / component
        if current.is_symlink():
            raise BundleError(f"symlinked source is not allowed: {name}")
    if not current.resolve(strict=True).is_relative_to(root):
        raise BundleError(f"source path escapes repository: {name}")
    if not stat.S_ISREG(current.stat().st_mode):
        raise BundleError(f"source must be a regular file: {name}")
    return current


def load_files(root):
    selection = source_file(root, "distribution/files.json")
    spec = json.loads(selection.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if (not isinstance(spec, dict) or set(spec) != {"schema", "files"}
            or type(spec["schema"]) is not int or spec["schema"] != 1):
        raise BundleError("allowlist must contain schema 1 and files only")
    names = spec["files"]
    if not isinstance(names, list) or not names:
        raise BundleError("allowlist files must be a nonempty list")
    seen = set()
    selected = []
    for name in names:
        path = source_file(root, name)
        key = name.casefold()
        if key in seen:
            raise BundleError(f"duplicate source path: {name}")
        seen.add(key)
        selected.append((name, path))
    required = {"LICENSE", "RIGHTS.md", "THIRD_PARTY_NOTICES.md"}
    if not required.issubset({name for name, _ in selected}):
        raise BundleError("public bundle requires LICENSE, RIGHTS.md and THIRD_PARTY_NOTICES.md")
    return sorted(selected)


def add_member(archive, name, data):
    member = tarfile.TarInfo(name)
    member.size = len(data)
    member.mode = 0o644
    member.uid = member.gid = member.mtime = 0
    member.uname = member.gname = ""
    archive.addfile(member, io.BytesIO(data))


def build_bundle(root, revision, version, output):
    """Create a deterministic tar without replacing an existing output."""
    if not isinstance(revision, str) or not REVISION.fullmatch(revision):
        raise BundleError("revision must be a full 40-character hexadecimal commit")
    match = VERSION.fullmatch(version) if isinstance(version, str) else None
    if not match or any(p.isdigit() and len(p) > 1 and p[0] == "0"
                        for p in (match.group(4) or "").split(".")):
        raise BundleError("version must be vMAJOR.MINOR.PATCH with an optional SemVer prerelease")
    if tuple(map(int, match.group(1, 2, 3))) < (0, 2, 0):
        raise BundleError("use the historical release tool for pre-v0.2 bundles")
    root = Path(root).resolve(strict=True)
    selected = load_files(root)
    output = Path(output).absolute()
    if any(path.is_symlink() for path in (output, *output.parents)):
        raise BundleError("symlinked output paths are not allowed")
    resolved_output = output.resolve(strict=False)
    if resolved_output in {p.resolve() for _, p in selected}:
        raise BundleError("output cannot replace an allowlisted input")
    if os.path.lexists(output):
        raise BundleError(f"output already exists: {output}")
    if not output.parent.is_dir():
        raise BundleError("output parent directory must already exist")

    payloads = []
    for name, path in selected:
        before = path.stat()
        data = path.read_bytes()
        source_file(root, name)
        after = path.stat()
        if (before.st_size, before.st_mtime_ns, before.st_ino) != (
                after.st_size, after.st_mtime_ns, after.st_ino):
            raise BundleError(f"source changed during export: {name}")
        findings = text_findings(name, data)
        if findings:
            raise BundleError(findings[0])
        payloads.append((name, data))
    manifest = {
        "schema": 2,
        "source": {"repository": REPOSITORY, "commit": revision.lower()},
        "version": version,
        "visibility": "public",
        "public_redistribution_grant": True,
        "license": {"spdx": "MIT", "file": "LICENSE", "notices": "THIRD_PARTY_NOTICES.md"},
        "files": [{"path": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
                  for name, data in payloads],
    }
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".bundle-", suffix=".tar", dir=output.parent,
                                         delete=False) as handle:
            temporary = Path(handle.name)
            with tarfile.open(fileobj=handle, mode="w", format=tarfile.PAX_FORMAT) as archive:
                add_member(archive, MANIFEST, manifest_bytes)
                for name, data in payloads:
                    add_member(archive, name, data)
            handle.flush()
            os.fsync(handle.fileno())
        # Hard-link publication is atomic and refuses a concurrently created output.
        os.link(temporary, output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, help="full source commit; not verified by this tool")
    parser.add_argument("--version", required=True, help="vMAJOR.MINOR.PATCH or a prerelease such as -dev")
    parser.add_argument("--output", required=True, type=Path, help="new uncompressed tar; no overwrite")
    args = parser.parse_args(argv)
    try:
        manifest = build_bundle(Path(__file__).resolve().parents[1], args.revision, args.version, args.output)
    except (BundleError, OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.exit(1, f"bundle: {error}\n")
    print(f"Created public candidate {args.output} ({len(manifest['files'])} files); review source and notices.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
