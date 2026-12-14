"""Looking Complicated — a one-line honest excuse for a missed deadline.

Writes the entry line to /output/entry.txt as UTF-8 with no trailing
newline. Deterministic, standard library only, no inputs.
"""

import os

ENTRY = (
    "Honestly, I spent Monday making it look complicated so nobody "
    "would ask why it still isn't done on Friday."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: UTF-8 text of 1 to 280 characters, not only white
    # space, and a single line with no trailing newline.
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
