#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Deterministic, no network, no external files. Writes one original
one-line apology to /output/entry.txt (or $OUTPUT_DIR/entry.txt)
and self-checks the gate: 1-200 characters, a single line of UTF-8 text.
"""

import os
import sys

ENTRY = "I'm sorry \u2014 I was so certain I'd fixed your bug that I deleted the backup, just in case it tried to come back."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    # Gate self-check: 1-200 characters, single line, non-whitespace.
    if not (1 <= len(text) <= 200):
        print(f"FAIL: entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
