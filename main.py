"""Sell a Comb to a Bald Man in One Line — make.fun entry (r2).

Writes a single sales line (1-199 chars) to /output/entry.txt.
The pitch is played dead straight: a real offer with a price, a
reason the buyer can act on, and the laugh landing in the last words.
"""

import os

LINE = "This $4 comb guarantees zero bad hair days: on your head it cannot snag, cannot tangle, cannot fail \u2014 and in a pinch, it doubles as a very small rake."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Sold dead straight: price up front, reason in the middle, laugh at the end.
