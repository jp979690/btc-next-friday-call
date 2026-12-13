"""Write one exact Bitcoin call for next Friday, with its one reason.

The entry is a single line of at most 160 characters: an exact USD
number, then the positioning fact that makes shorts the crowded side.
Revised after a first run to keep the call checkable in one read.
"""

import os

LINE = (
    "BTC $96,850 next Friday: nine straight days of spot-ETF inflows "
    "absorbing miner selling with perp funding flat means shorts, "
    "not buyers, are the crowded side."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
