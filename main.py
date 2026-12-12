"""Phone dies at 1%, one line, no charger in sight. Gate: max 140 chars."""

import os
from pathlib import Path

TEXT = "7:40, phone at 1%, i whispered please at it and typed 'on my way' anyway. died before send. i was still in my towel."
MAX_LEN = 140


def main() -> None:
    if len(TEXT) > MAX_LEN:
        raise SystemExit(f"joke runs {len(TEXT)} chars, gate is {MAX_LEN}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"[{len(TEXT)} chars]")


if __name__ == "__main__":
    main()
