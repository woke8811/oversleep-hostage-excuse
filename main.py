#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With - make.fun entry.

One line of comedy, 120 characters at most. The excuse stages the
bedroom as a hostage negotiation and lets the alarm clock betray you,
which is the part everyone who oversleeps secretly believes.
"""
import os

# Draft history: v1 had the eyelids winning a staring contest; the
# hostage version is shorter and the betrayal lands harder.
LINE = (
    "My bed staged a hostage negotiation, and my alarm clock, "
    "tragically, took its side."
)
CAP = 120

# Gate guard: one line only, no padding, inside the character cap.
assert "\n" not in LINE and LINE.strip() == LINE


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
