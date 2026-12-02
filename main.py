#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the single line the GPS says out loud at the moment it finally
gives up on the driver, to entry.txt inside the output directory.
"""

import os

LINE = "You ignored twelve of my instructions. I am now a clock."


def validate(line):
    """Mirror the sealed gate: 1-200 UTF-8 chars, not whitespace only."""
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    line.encode("utf-8")


def main():
    validate(LINE)
    payload = LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(payload)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
