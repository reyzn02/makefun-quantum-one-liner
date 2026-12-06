"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Stdlib only.
"""

import os

LINE = "People ask if I'm fast. I finished this sentence before I started it, and I also never will."


MAX_CHARS = 280


def write_entry(path, text):
    """Write the entry line to path, creating parent dirs as needed."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
