"""The worst sentence in a code review.

It names the exact moment trust dies: all 47 review comments marked
resolved, yet not a single line changed. It is the kind of thing a real
reviewer would say across a desk — specific, verifiable, and quietly
devastating — rather than a stock complaint about code that "works".
"""

import os

ENTRY = "You marked all 47 of my review comments resolved without changing a single line."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
