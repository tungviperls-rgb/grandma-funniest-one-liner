#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry v4.

Prints the winning one-liner and writes it to entry.txt and output.txt
in $MAKEFUN_OUTPUT_DIR when set, otherwise the current directory.
Gate: at most 120 characters and at most 120 UTF-8 bytes.
"""

import os
import sys

LINE = (
    "Sweetheart, I traded Grandpa's cemetery plot. "
    "He can spend eternity by his first wife. She started it."
)
MAX_CHARS = 120
MAX_BYTES = 120


def check_gate(line):
    chars = len(line)
    byte_count = len(line.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"line is {chars} characters, over the {MAX_CHARS} gate")
    if byte_count > MAX_BYTES:
        raise ValueError(f"line is {byte_count} bytes, over the {MAX_BYTES} gate")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    return chars, byte_count


def main():
    chars, byte_count = check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "output.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({chars} chars / {byte_count} bytes, gate {MAX_CHARS})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
