"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes exactly one line — the funniest thing a washing machine
would say — to /output/entry.txt.
"""

import os

ENTRY = "I spin 1,200 times a minute, eat one sock per load, and still get blamed for shrinking your favourite shirt. Rude."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
