"""The Honest Excuse — one line for the boss.

Apology first, then the confession: the ritual of restarting the
first ten minutes, because beginnings are the only strength, and
the deadline consequence landing last.
"""

import os

LINE = (
    "Sorry, honestly — I kept restarting the first ten minutes "
    "because beginnings are the only part I'm good at, and I "
    "polished the opening until the deadline walked past."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
