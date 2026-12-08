# SPDX-License-Identifier: MIT
"""Emit the final One-Line Memecoin Pitch entry text to /output/entry.txt."""
import os

ENTRY = (
    '$SNOOZE pays holders to do nothing: our whitepaper is one page, our roadmap is a nap, and selling early means you tuck everyone else in.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
