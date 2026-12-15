"""Emit this entry's one line for the grader.

The line lives in entry.txt next to this script. Running the script
copies those bytes, untouched, into the directory named by the
MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
import sys
from pathlib import Path


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        fail(f"missing entry file: {source}")

    payload = source.read_bytes()
    if not payload.strip():
        fail("entry.txt is empty")
    raw_out = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw_out:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    out_dir = Path(raw_out)
    out_dir.mkdir(parents=True, exist_ok=True)

    destination = out_dir / "entry.txt"
    destination.write_bytes(payload)
    os.chmod(destination, 0o644)

    written = destination.read_bytes()
    if written != payload:
        fail("copied entry.txt does not match the source bytes")
    print(f"wrote {destination} ({len(payload)} bytes)")


if __name__ == "__main__":
    main()
