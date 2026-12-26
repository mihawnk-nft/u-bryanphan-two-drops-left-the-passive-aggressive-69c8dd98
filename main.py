"""Two Drops Left - make.fun entry.

Writes one passive-aggressive coffee-machine note to /output/entry.txt.
Pure stdlib, no network, fully deterministic.
"""

import os

NOTE = (
    "Whoever left two drops: thank you \u2014 technically coffee, "
    "emotionally a prank. Please brew a fresh pot next time, superstar."
)
DST = "/output/entry.txt"


def main():
    assert 1 <= len(NOTE) <= 180
    assert "\n" not in NOTE
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print("wrote %s (%d chars)" % (DST, len(NOTE)))


if __name__ == "__main__":
    main()
