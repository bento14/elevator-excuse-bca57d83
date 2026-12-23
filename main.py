"""One-line first-person elevator excuse (<=160 chars) for make.fun.

Upgrade v2: v1 Floor-13 premise dropped r1 1439 -> r2 1905, so this
replaces it with a cab-specific grudge (taped-over inspection date);
see CANDIDATES.md for the 20-candidate copywriter + eval-frameworks gate.
"""

import os

LINE = "Ding. I stopped between 2 and 3 because my inspection certificate expired in March, and management keeps taping a newer date over it like I cannot read."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
