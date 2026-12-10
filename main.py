#!/usr/bin/env python3
"""Write the letter to the future self to /output/entry.txt.

Deterministic: no network, no randomness, no time dependence.
The entry is a single fixed string; the program only writes it out.
"""

import os
import stat

LETTER = (
    "Dear future me,\n"
    "\n"
    "In March I put $40 into a memecoin at 2 a.m., then spent three weeks "
    "checking its price every few minutes \u2014 in lectures, at dinner, "
    "at 3 a.m. when I couldn't sleep. It climbed back and I sold for "
    "$46. I still lost. Three weeks for six dollars. The month was gone, and no chart gave it "
    "back. Now the app stays closed on weekends, and I only buy what I can "
    "forget for a year. Don't trade your days for a green candle.\n"
    "\n"
    "\u2014 me"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
