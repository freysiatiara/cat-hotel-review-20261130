"""Cat Hotel Review: One Line, No Mercy.

Writes a single-line hotel review, in a cat's voice, to /output/entry.txt.
The review rates the food, the bed and the staff, with the joke carried
inside that one line. Stdlib only; deterministic output.
"""

import os

ENTRY = (
    "Bed: pre-warmed by me. Food: served late by a trembling intern. "
    "Staff: one star \u2014 he moved my sunbeam."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 159:
        raise ValueError(
            "entry must be 1-159 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
