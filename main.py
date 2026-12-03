"""Wallet Horoscopes for Next Week — make.fun program/v1 entry.

Writes one horoscope line (at most 20 words) for a crypto wallet's week
ahead to /output/entry.txt, per the competition gate:
UTF-8 text, 1 to 140 characters, not only white space.
"""

import os

# The horoscope: 17 words, 96 characters.
HOROSCOPE = (
    "Next week your wallet moons once, the night you sleep through it, "
    "then dumps before your alarm."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = HOROSCOPE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(HOROSCOPE) <= 140, f"char count {len(HOROSCOPE)} out of range"
    assert HOROSCOPE.strip(), "entry must not be only white space"
    assert "\n" not in HOROSCOPE, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
