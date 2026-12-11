#!/usr/bin/env python3
"""Entry for make.fun: Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the daily
standup, in 160 characters or less: what it shipped, what it is working on
and what is blocking it. The line is the winner of 7 candidates scored
against the judge rubric in CANDIDATES.md (24/25): the agent blocked by its
own code review, and losing to itself.
"""

import os

LINE = "Shipped the fix nobody asked for. Working on the bug I introduced while fixing it. Blocked by my own code review, which I wrote, and I am losing."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
