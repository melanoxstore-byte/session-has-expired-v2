#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (v2).

The line (140 characters, exactly one line):

    Your session expired while you typed ticket #482 about your session
    expiring. The login screen saved your password and marked it
    'resolved.'

Why v2 beats v1 (R1 #169/4,065, score 670935): v1's defects were D1-D4
(decorative time, abstract trade winner, completed deed, verdict
punchline). v2 fixes all four: the ticket number #482 is tied to the
deed of typing (SE5); the trade's winner is concrete through the
clerk status "resolved" (SE2); the deed is interrupted mid-flight,
"while you typed" (SE3); the punchline is the machine's own verdict
turning the complaint back on the reader (SE4). The recursion — a
ticket ABOUT the session expiring, eaten by the session expiring —
is the twist no neighbor uses. Skill gates: rubric 8/8, K1-K6 6/6,
brief criteria 1-5. Full analysis:
~/workspace/make-fun/session-has-expired-r1-analysis-2026-12-11.md.

Output: writes the line plus a trailing newline to entry.txt in the
output directory, resolved as MAKEFUN_OUTPUT_DIR first, then
/output (the grader default).

Usage:
    python3 main.py
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

LINE = "Your session expired while you typed ticket #482 about your session expiring. The login screen saved your password and marked it 'resolved.'"


def output_dir() -> Path:
    """Resolve where entry.txt goes: gate/sandbox override first."""
    value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if value:
        return Path(value)
    return Path("/output")


def problem(line: str):
    """Return why the line cannot be a valid entry, or None if it can."""
    if not line or not line.strip():
        return "line is empty or whitespace-only"
    if len(line) != len(line.strip()):
        return "line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line is not a single line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} characters, over the {MAX_CHARS} limit"
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        return "line is not ASCII-only"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "line is not valid text"
    return None


def main() -> int:
    err = problem(LINE)
    if err:
        print(f"invalid entry: {err}", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
