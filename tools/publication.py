"""Bounded public-source checks; not a secret scan or Git-history clearance."""

from __future__ import annotations

import os
from pathlib import Path, PurePosixPath
import re
import subprocess


IGNORED = {".git", "__pycache__", ".venv", "node_modules", "artifacts"}
# Match known disclosure categories without logging their actual contents.
RULES = (
    ("personal guidance dependency", re.compile(
        r"github\.com/rexus/codex-guidance(?:[/#?\s)\"']|$)|\.codex[/\\]+guidance", re.I)),
    ("private consumer reference", re.compile(
        r"github\.com/(?:codeoof/nordverk|rexus/eron)(?:[/#?\s)\"']|$)", re.I)),
    ("personal machine path", re.compile(
        r"[A-Z]:[/\\]+Users[/\\]+[^/\\\s\"']+|"
        r"/mnt/[a-z]/Users/[^/\s\"']+|/(?:home|Users)/[A-Za-z0-9._-]+/", re.I)),
    ("retained machine run path", re.compile(
        r"/(?:var/)?tmp/[A-Za-z0-9_-]+\.[A-Za-z0-9]{6,}(?:/|[\s\"')]|$)")),
    ("credential material", re.compile(
        r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|"
        r"github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}")),
)
PRIVATE_NAMES = {".env", "credentials", "secrets", "id_rsa", "id_ed25519"}
PRIVATE_SUFFIXES = {".pem", ".key", ".pfx", ".p12"}


def text_findings(name: str, data: bytes) -> list[str]:
    """Report only a path, line and category; never reproduce a matched value."""
    try:
        text = data.decode("utf-8-sig")
    except UnicodeError:
        return []  # Binary/proprietary-content review remains a human release obligation.
    return [
        f"{name}:{number}: {reason}"
        for number, line in enumerate(text.splitlines(), 1)
        for reason, expression in RULES if expression.search(line)
    ]


def tracked_ignored_findings(root: Path) -> list[str]:
    """Refuse tracked local-only paths; plain export trees require no Git executable."""
    if not (root / ".git").exists():
        return []
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(root), "ls-files", "-z", "--cached"],
            capture_output=True, check=False, timeout=30,
        )
        if result.returncode:
            return ["Git index: unable to verify excluded tracked paths"]
        names = result.stdout.decode("utf-8").split("\0")
    except (OSError, UnicodeError, subprocess.TimeoutExpired):
        return ["Git index: unable to verify excluded tracked paths"]
    return [
        f"{name}: tracked source in excluded local directory"
        for name in names if name and any(part in IGNORED for part in PurePosixPath(name).parts)
    ]


def source_findings(root: Path) -> list[str]:
    """Inspect current files, including untracked files, without following symlinks."""
    root = root.resolve(strict=True)
    findings = tracked_ignored_findings(root)
    for directory, folders, names in os.walk(root, followlinks=False):
        for folder in list(folders):
            if folder in IGNORED:
                folders.remove(folder)
            elif (Path(directory) / folder).is_symlink():
                relative = (Path(directory) / folder).relative_to(root).as_posix()
                findings.append(f"{relative}: symlinked public source directory")
                folders.remove(folder)
        for name in names:
            if name in IGNORED:
                continue
            path = Path(directory) / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                findings.append(f"{relative}: symlinked public source file")
                continue
            if (name.casefold() in PRIVATE_NAMES or name.casefold().startswith(".env.")
                    or path.suffix.casefold() in PRIVATE_SUFFIXES):
                findings.append(f"{relative}: restricted public source filename")
                continue
            if not path.is_file():
                findings.append(f"{relative}: public source must be a regular file")
                continue
            findings.extend(text_findings(relative, path.read_bytes()))
    return findings
