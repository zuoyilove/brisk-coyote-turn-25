#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the one-line money plan to /output/entry.txt. The sealed gate
requires UTF-8 text of 1 to 240 characters, not only white space, and the
judge reads exactly one line, so the text must hold no line break.
"""

import os

ENTRY = (
    "Monday morning: spend $25 on five $5 thrift phone chargers, list each "
    "at $12 on Marketplace today; unsold by Wednesday, cut to $9 or two "
    "for $15 - target $60 by Sunday, and if nothing sells, relist the lot "
    "for $25 to get the stake back."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate needs 1-240"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
