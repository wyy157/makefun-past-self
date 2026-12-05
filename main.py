"""One Line to Your Past Self Before That Trade.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Past me, step away from the keyboard: that SOL long at $57.04 you're "
    "about to ape into with 10x leverage is the top, and by Friday you'll be "
    "staring at the liquidation email wondering why you never learn — close "
    "the tab and go outside."
)


def main():
    # Gate: the entry must be 1-280 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
