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
