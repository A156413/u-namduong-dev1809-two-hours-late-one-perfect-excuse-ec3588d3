#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after waking up two hours
late: under 25 words, one line, funny and relatable. The cat did it,
but the panic is real and the sprint is already on.

Usage:
    python3 main.py           print the entry and write entry.txt
    python3 main.py --check   validate the entry against the rules
"""

import os
import sys

ENTRY = (
    "Boss, I'm two hours late because my cat slept on all five alarms "
    "like a furry snooze button. Sprinting in now, sorry!"
)

MAX_WORDS = 24  # contest says under 25 words
MAX_CHARS = 180  # sealed gate: 1 to 180 characters


def validate(text: str) -> list[str]:
    """Return rule violations; an empty list means the entry is legal."""
    problems: list[str] = []
    words = text.split()
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words, over the under-25 limit")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters, over the {MAX_CHARS} gate")
    if "\n" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    # The joke only lands if the scenario is unmistakable: it must be
    # addressed to the boss and admit the two-hour oversleep up front.
    lowered = text.lower()
    if not lowered.startswith("boss"):
        problems.append("entry must address the boss")
    if "two hours late" not in lowered:
        problems.append("entry must admit being two hours late")
    return problems


def write_entry(text: str) -> str:
    """Write entry.txt to /output if writable, else ./output."""
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if "--check" in args:
        problems = validate(ENTRY)
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"OK: {len(ENTRY.split())} words, {len(ENTRY)} characters, one line")
        return 0
    print(ENTRY)
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
