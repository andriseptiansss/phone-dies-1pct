#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Revised: a clock time up front, towel at the end, no explaining
clause in between. Writes the joke to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Gate from RULES.txt: UTF-8, 1 to 140 characters.
"""

import os
from pathlib import Path

LINE = (
    "7:40, phone at 1%, i whispered please at it and typed 'on my way' "
    "anyway. died before send. i was still in my towel."
)

MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN or not LINE.strip():
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(LINE)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
