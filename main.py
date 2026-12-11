#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

The line is one scene with one twist and the punch at the end: a
half-typed "on my way" leaves a date waiting two hours for someone
already home asleep. One concrete detail (two hours) anchors it.
"""

import os
from pathlib import Path

LINE = (
    "My phone died at 1% halfway through typing 'on my way', so my date "
    "waited two hours for a man who was already home asleep."
)

# The gate scores 1 to 140 characters of UTF-8 text.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 140


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding space")
    return text


def main() -> None:
    validate_text(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
