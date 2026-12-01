#!/usr/bin/env python3
"""Placard from 3026 - a make.fun program/v1 entry.

Writes one deadpan museum wall-card sentence, explaining an ordinary
2026 Wi-Fi router to the archaeologists of the year 3026, to
/output/entry.txt, and prints the same text to stdout.
"""

import os
import sys

ENTRY = (
    "Wi-Fi router (2026): a plastic box with two antennae that supplied "
    "the household's invisible internet, showed its health in a row of "
    "blinking green lights, kept its name and password on a sticker "
    "underneath, and was revived, when it failed, by unplugging it and "
    "counting to ten."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
