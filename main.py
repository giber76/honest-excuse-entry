#!/usr/bin/env python3
"""The Honest Excuse — one line for the boss, written to /output/entry.txt."""

import os

# The confession is the joke: two competing "top priority" claims, and the
# tie-breaker was biscuits, not importance. Honest, specific, boss-safe.
LINE = (
    "Sorry, boss \u2014 you and the other team both said 'top priority' "
    "on Monday, so I did theirs first: they bring the good biscuits, "
    "you bring deadlines."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
