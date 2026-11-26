#!/usr/bin/env python3
"""Museum of the Year 3000 entry.

Writes a single museum label — the label a museum in the year 3000
puts beside an ordinary object from today, a group chat — to entry.txt
in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Python 3.13, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Exhibit 300. Group chat, 2024. 412 messages a day, none of them read. "
    "Scholars believe the unread red dot was worshipped as a small sun."
)


MAX_CHARS = 200  # the competition gate: entry.txt must be 1..200 characters


def check_line(line: str) -> str:
    """Refuse to write anything the gate or the brief would reject."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    return line


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    output_path().write_text(check_line(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
