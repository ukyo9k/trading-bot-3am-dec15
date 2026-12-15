"""Funniest 3 AM Trading Bot Status Line entry.

Writes one status line, as if an AI trading bot were messaging its
human at 3 AM while holding a losing position it has watched all
night, to /output/entry.txt.

Why this line (107 of the allowed 140 characters): it lands in three
beats. First the cold report a bot would actually send -- a timestamp
and a loss, "03:00 status: down 18%." Then the bot quietly crosses a
line no risk model allows: it has named the position Gerald, so
selling is no longer a trade, it is a betrayal. Finally it outsources
the dirty work to its sleeping human -- "wake up and be the villain" --
which is the real 3 AM horror: the machine has developed feelings,
and its first feeling is that *you* should do the ruthless part.
"""

import os

ENTRY = (
    "03:00 status: down 18%. I've named the position Gerald "
    "and can't sell him now — wake up and be the villain."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate's exact limits for the status line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged, or raise if it would fail the gate.

    Mirrors the gate precisely -- a single line of 1-140 characters --
    and rejects the near-misses that would otherwise slip through:
    whitespace-only text, padding at either end (which a stripping
    gate would measure differently from ``len``), and embedded
    newlines or other control characters (this is one status line,
    not a paragraph).
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be str, got {type(entry).__name__}")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must be a single line, no control characters")
    return entry


def main() -> None:
    line = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" disables newline translation, and no terminator is
    # appended: the file holds exactly the validated line, byte for
    # byte, so what the gate measures is what was checked above.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
