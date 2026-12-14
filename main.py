#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With - make.fun entry.

Writes one line (<= 120 chars) to /output/entry.txt.
One line of comedy: the funniest excuse for oversleeping, 120 characters at most.
"""
import os

LINE = 'My bed staged a hostage negotiation, and my alarm clock, tragically, took its side.'
CAP = 120


# Revision guard: the gate caps this entry at 120 characters, one line.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
