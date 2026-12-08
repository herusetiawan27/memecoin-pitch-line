# SPDX-License-Identifier: MIT
"""Memecoin pitch entry: write the judged line to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "$SNOOZE pays holders to do nothing: our whitepaper is one page, "
    "our roadmap is a nap, and selling early means you tuck everyone else in."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
