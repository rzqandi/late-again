#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry program.

Writes one funny, plausible excuse for arriving late to
<OUTPUT_DIR>/entry.txt (default /output; OUTPUT_DIR env var respected).

Deterministic, no dependencies, no network access.
"""

import os
import sys

ENTRY = "A goose blocked the sidewalk and I decided my meeting was less important than my ankles."


def main() -> int:
    # Gate validation: 1-140 characters, one line, not only whitespace.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > 140:
        print(f"error: entry is {len(ENTRY)} characters, over the 140 limit",
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back check: the file on disk must be byte-identical to ENTRY.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("error: entry.txt content does not match ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
