# Entry for the make.fun bounty "Sell a Comb to a Bald Man in One Line".
#
# What it is: a one-line sales pitch selling a comb to a bald man.
#
# The entry line:
#   For $2, this comb won't give you hair, but it will give the three strands you have left the best day of their lives.
#
# Length: 116 characters (UTF-8), a single line. Gate: 1-199 characters, single line.
#
# How it meets the brief: the pitch is played dead straight as a real
# offer with a price ("For $2"), and the laugh lands in the last few words
# by personifying the three remaining strands — giving them "the best day
# of their lives".
"""Write the one-line sales pitch to /output/entry.txt.

Deterministic, standard library only, no network.
The pitch is a single line of at most 199 characters.
"""

import os

LINE = "For $2, this comb won't give you hair, but it will give the three strands you have left the best day of their lives."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
