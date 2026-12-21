"""Santa's Late Delivery Excuse — a one-line make.fun entry.

Writes Santa's excuse for a late Christmas delivery to /output/entry.txt.
The gag turns on the last word: a weighted blanket by the fire is a cozy
trap, and Santa pleads entrapment under elf law. Warm address ("dear"),
short setup, the legal punchline lands last — nothing explains the joke.
"""

import os

LINE = (
    "Sorry I'm late, dear — the last house left a weighted blanket "
    "by the fire, and under elf law, that's entrapment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
