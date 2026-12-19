#!/usr/bin/env python3
"""Grandma's funniest one-liner text message (make.fun entry, v5).

Prints one line of at most 120 characters and writes it to entry.txt
inside $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Sweetheart, you left your dating app open. Forty men replied. "
    "I picked Dale. He has a truck and teeth."
)

# Competition gate is 120; keep a safety margin at 115 for both
# characters and bytes, ASCII only.
MAX_CHARS = 115
MAX_BYTES = 115


def check_gate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if len(text.encode("ascii")) > MAX_BYTES:
        raise ValueError(f"entry is {len(text.encode('ascii'))} bytes, over {MAX_BYTES}")


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Pin encoding and newline so the byte count is identical on every
    # platform (no locale encoding, no CRLF translation).
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="ascii", newline="\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
