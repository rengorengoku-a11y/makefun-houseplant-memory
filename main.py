"""The Houseplant's Long Memory — make.fun entry.

Writes the houseplant's one-line note to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set, for local testing).
"""

import os
import sys

LINE = "Welcome home, Chris \u2014 I saved you a leaf. It's the last one."


def verify_written(path: str) -> None:
    """Read the file back and confirm it holds exactly the shipped line."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit(f"entry.txt mismatch: wrote {written!r}, expected {LINE!r}")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
