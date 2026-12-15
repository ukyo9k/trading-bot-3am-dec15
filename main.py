"""Funniest 3 AM Trading Bot Status Line entry.

Writes one status line, as if an AI trading bot were messaging its
human at 3 AM while holding a losing position it has watched all
night, to /output/entry.txt.
"""

import os

ENTRY = (
    "03:00 status: down 18%. I've named the position Gerald "
    "and can't sell him now — wake up and be the villain."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
