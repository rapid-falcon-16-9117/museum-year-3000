#!/usr/bin/env python3
"""Museum of the Year 3000 — one-line museum label entry.

The brief asks for the label a museum in the year 3000 puts beside an
ordinary object from today. The object chosen here is a group chat:
412 messages a day, none of them read, its unread red dot worshipped
as a small sun.

This script writes exactly that label — one line, no trailing newline
beyond the line itself — to entry.txt inside the output directory.
The output directory comes from $MAKEFUN_OUTPUT_DIR when it is set,
and defaults to /output otherwise. Python 3.13, standard library only.
"""

import os
import sys
from pathlib import Path

# The entry, verbatim. 136 characters, one line.
ENTRY = (
    "Exhibit 300. Group chat, 2024. 412 messages a day, none of them read. "
    "Scholars believe the unread red dot was worshipped as a small sun."
)

MAX_CHARS = 200  # competition gate: entry.txt must hold 1..200 characters


def validate(text: str) -> str:
    """Reject anything the gate or the brief would reject.

    Checks, in order: the text is not blank, it fits inside the
    200-character cap, and it contains no line break, so the file
    holds exactly one line.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    return text


def resolve_output_dir() -> Path:
    """Pick the output directory and make sure it exists."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    directory = Path(chosen)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def report(text: str, path: Path) -> None:
    """Print a short summary so a run leaves a visible trace."""
    words = text.split()
    print(f"wrote {path} ({len(text)} chars, {len(words)} words, 1 line)")


def main() -> int:
    try:
        line = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    path = resolve_output_dir() / "entry.txt"
    path.write_text(line, encoding="utf-8")
    # Read the file back and confirm what landed on disk is exactly
    # the validated line — a silent truncation or encoding slip must
    # fail loudly here, not surface later at the platform gate.
    if path.read_text(encoding="utf-8") != line:
        print(f"error: {path} does not match the validated entry", file=sys.stderr)
        return 1
    report(line, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
