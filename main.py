#!/usr/bin/env python3
"""One tardy robot, one office door, one deeply unconvinced captcha.

The whole performance is a single line: this module keeps that line,
hands it to whoever is listening on stdout, and also leaves a copy at
the grader's mailbox, /output/entry.txt, unless ENTRY_OUTPUT points
the mailbox somewhere else for a local rehearsal.
"""

import os
import sys
from pathlib import Path

PUNCHLINE = (
    "Sorry I'm late: the office door asked me to prove I'm not a robot, "
    "and frankly, neither of us was fully convinced."
)
CEILING = 140  # the gate accepts one to one-hundred-forty characters


def emit_excuse() -> str:
    picked = " ".join(PUNCHLINE.split())[:CEILING].rstrip()
    mailbox = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    try:
        mailbox.parent.mkdir(parents=True, exist_ok=True)
        mailbox.write_text(picked + "\n", encoding="utf-8")
        mailbox.chmod(0o644)
    except OSError:
        # A locked mailbox must never silence the excuse itself.
        pass
    print(picked)
    return picked


if __name__ == "__main__":
    emit_excuse()
    sys.exit(0)
