#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Standard library only.

Angle (brainstormed, not a platitude): starting over is not a grand
restart, it is a small familiar ritual that proves who you still are.
Cooking a meal you loved is concrete, doable today, warm, and specific
to the person -- it says identity survives in what your hands remember,
not in a new plan. No journeys, no chapters, no silver linings.
One sentence, plain words, easy to tape to a mirror.
"""

import os

LINE = "Cook the meal you loved before everything changed; taste who you still are."

# Gate: /output/entry.txt must be UTF-8 text of 1-120 characters.
assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
assert LINE.strip() == LINE and LINE.count(".") <= 1


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
