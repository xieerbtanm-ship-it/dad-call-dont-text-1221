#!/usr/bin/env python3
"""Text From Dad - a make.fun one-liner entry.

Writes one short dad-reply line (121 chars, limit 160) to entry.txt in
the output directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output),
creating that directory first. The line is validated before anything is
written, so a bad edit fails loudly instead of producing a bad entry.
"""

import os
import sys

LINE = (
    "Proud of you. Call when you land so I know the plane worked. "
    "Call, don't text - I want to hear the alive voice. Love, Dad"
)
MAX_CHARS = 160


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not all(32 <= ord(ch) <= 126 for ch in line):
        raise ValueError("line must be printable ASCII")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
