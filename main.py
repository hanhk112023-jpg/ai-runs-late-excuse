#!/usr/bin/env python3
"""AI Runs Late: one excuse line from an AI assistant (1-140 characters).

Deterministic, no network. Prints the line to stdout and writes it to
/output/entry.txt (overridable via the ENTRY_OUTPUT environment variable).
Always exits 0, even if the output file cannot be written.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: the office door asked me to prove I'm not a robot, "
    "and frankly, neither of us was fully convinced."
)
MAX_CHARS = 140  # gate: UTF-8 text of 1 to 140 characters


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        text = text[:MAX_CHARS].strip()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
