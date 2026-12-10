"""Project-owned check for the accepted synthetic restore contract."""

import hashlib
from pathlib import Path
import tempfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from restore import restore


def main():
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        source = root / "backup.bin"
        data = bytes(range(256)) * 2
        source.write_bytes(data)
        expected = hashlib.sha256(data).hexdigest()
        recovered = root / "recovered.bin"
        restore(source, recovered, expected)
        assert recovered.read_bytes() == data
        assert hashlib.sha256(recovered.read_bytes()).hexdigest() == expected
        try:
            restore(source, root / "refused.bin", "0" * 64)
        except ValueError:
            pass
        else:
            raise AssertionError("incorrect checksum accepted")
        assert not (root / "refused.bin").exists()
        recovered.write_bytes(b"existing destination")
        try:
            restore(source, recovered, expected)
        except FileExistsError:
            pass
        else:
            raise AssertionError("existing destination overwritten")
        assert recovered.read_bytes() == b"existing destination"
        assert source.read_bytes() == data
    print("Restore contract passed: exact bytes, checksum refusal and no overwrite.")


if __name__ == "__main__":
    main()
