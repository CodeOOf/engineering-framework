"""A checksum-bound restore for the isolated example; no overwrite or live data."""

import hashlib
from pathlib import Path


def restore(backup: Path, destination: Path, expected_sha256: str) -> None:
    data = backup.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_sha256:
        raise ValueError("backup does not match the accepted checksum")
    with destination.open("xb") as handle:
        handle.write(data)
