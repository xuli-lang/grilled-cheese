#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes a single-sentence recipe to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Butter the outside of two sourdough slices, layer sharp cheddar "
    "with Gruyere, cook on low 3 minutes per side until golden, and lid "
    "the pan so the cheese melts before the bread burns."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate: one line, 1-200 characters, not only whitespace.
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 characters, got {len(ENTRY)}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Verify the written file reads back exactly as ENTRY.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")  # raises if the file is not valid UTF-8
    assert written == ENTRY, "written file does not match ENTRY"
    assert 1 <= len(written) <= 200, f"written file must be 1-200 characters, got {len(written)}"
    assert not written.endswith("\n"), "entry must not end with a trailing newline"
    assert written.endswith("."), "entry must be one complete sentence ending with a period"

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
