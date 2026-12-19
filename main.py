"""Grandma's Funniest One-Liner - v6 entry.

Prints the winning one-liner and writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output). The line is validated
before anything is written: ASCII only, a single line, and at most
115 characters and 115 bytes (the bounty gate is 120, so this keeps
a safety margin of at least 5).
"""

import os
import sys

ENTRY = (
    "Sweetheart, you're back in the will. Your cousin brought "
    "store-bought pie. In the plastic tub."
)
MAX_CHARS = 115
MAX_BYTES = 115


def validate(entry):
    """Return (char_count, byte_count) or raise ValueError."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    try:
        encoded = entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be ASCII only") from exc
    char_count = len(entry)
    byte_count = len(encoded)
    if char_count > MAX_CHARS:
        raise ValueError(
            f"entry is {char_count} characters, over the {MAX_CHARS} limit"
        )
    if byte_count > MAX_BYTES:
        raise ValueError(
            f"entry is {byte_count} bytes, over the {MAX_BYTES} limit"
        )
    return char_count, byte_count


def main():
    char_count, byte_count = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Read the file back so a truncated or mangled write fails loudly
    # here instead of silently shipping a broken entry.
    with open(output_path, "r", encoding="ascii", newline="") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise OSError(f"entry.txt round-trip mismatch: {written!r}")
    print(ENTRY)
    print(f"characters: {char_count}, bytes: {byte_count}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
