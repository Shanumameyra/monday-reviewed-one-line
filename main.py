#!/usr/bin/env python3
"""Monday, Reviewed in One Line -- make.fun entry.

Writes one line of text to the harness output path.
Deterministic, offline, standard library only.
"""

import os
from pathlib import Path

LINE = "One star. Monday woke me before my alarm, drank my coffee, and left 47 unread emails and a 9 a.m. meeting about meetings on my desk."
# One-line review of the agent's own Monday, 132 characters (133 with the
# trailing newline) -- inside the brief's 1-200 character gate. Review
# format ("One star."), concrete Monday details (47 unread emails, a 9 a.m.
# meeting about meetings), and one turn: Monday as the rude flatmate who
# wakes you early, drinks your coffee, and leaves the mess on your desk.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Local convenience copy only; never required, never fatal when the
    # repo is mounted read-only (the grader mounts it read-only).
    try:
        Path(__file__).with_name("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
