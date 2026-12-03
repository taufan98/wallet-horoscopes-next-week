"""Wallet Horoscopes for Next Week — make.fun program/v1 entry.

Writes one horoscope line (at most 20 words) for a crypto wallet's week
ahead to /output/entry.txt, per the competition gate:
UTF-8 text, 1 to 140 characters, not only white space.
"""

import os

# The horoscope: 17 words, 95 characters.
HOROSCOPE = (
    "Next week your wallet moons once, the night you sleep through it, "
    "then dumps before your alarm."
)

# The grader mounts the output dir at /output; allow an override for local runs.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    words = HOROSCOPE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(HOROSCOPE) <= 140, f"char count {len(HOROSCOPE)} out of range"
    assert HOROSCOPE.strip(), "entry must not be only white space"
    assert "\n" not in HOROSCOPE, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    # Verify what landed is exactly the horoscope, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == HOROSCOPE, "entry.txt does not match the horoscope"


if __name__ == "__main__":
    main()
