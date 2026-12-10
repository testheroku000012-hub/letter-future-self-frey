#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a one-line letter (<= 500 characters) to /output/entry.txt,
or to the path given as the first command-line argument.
Standard library only, fully deterministic.
"""

import os
import sys

LETTER = (
    "Dear future me, remember that midnight when the group chat was "
    "screaming and I threw two weeks of pay in a rush — right ticker, "
    "right logo, wrong contract — then sat in the dark watching the real "
    "coin pump without me while mine died to zero. Ten seconds of "
    "checking would have saved it. I didn't lose to the market; I lost "
    "to my own hurry. Excitement is not diligence: check the contract, "
    "not the logo, before you ever press buy again."
)


def main() -> int:
    # Guard the bounty constraints: one line, at most 500 characters.
    assert "\n" not in LETTER and "\r" not in LETTER
    assert 0 < len(LETTER) <= 500
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
