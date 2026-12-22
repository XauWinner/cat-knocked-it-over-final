"""Write one funny line: a cat's excuse for knocking something over.

The sealed gate reads /output/entry.txt as UTF-8 holding between 1 and
280 characters that are not whitespace alone. This program enforces a
stricter contract on itself before writing: exactly one line, at most
280 characters, and no trailing newline at the end of the file.
"""

import sys
from pathlib import Path

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")
LINE = "Your new boyfriend took my chair, ate my tuna, and called me 'chief' 3 times, so I knocked his keys behind the fridge. He lives here now."


def validate(text):
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line, with no newline")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} character cap"
        )
    text.encode("utf-8")
    return text


def main():
    """Validate the line, then write it to the output file and stdout."""
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    sys.stdout.write(line)


if __name__ == "__main__":
    main()
