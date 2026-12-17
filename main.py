#!/usr/bin/env python3
"""Write the three-step burnt-rice rescue entry to /output/entry.txt."""
import os

ENTRY = (
    "1. Don't stir or scrape. Spoon the pale top layer into a clean bowl, "
    "leaving the dark crust behind.\n"
    "2. Lay white bread on top, cover 5 minutes to absorb the smoke, "
    "then discard the bread.\n"
    "3. Fluff gently with a fork, add a pinch of salt, and serve at once."
)


def validate(entry):
    """Exactly three numbered steps, total length within 1-280 chars."""
    assert 1 <= len(entry) <= 280, f"length {len(entry)} out of bounds"
    lines = entry.split("\n")
    assert len(lines) == 3, "must be exactly three steps"
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), f"step {i} must start with '{i}. '"
        assert len(line) > 3, f"step {i} is empty"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
