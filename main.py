"""Grandma's Funniest One-Liner (make.fun entry, v3).

Writes the one-line text message to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``) and prints
it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "SWEETHEART, I joined Tinder as Hot4Bingo82. Three men wrote. "
    "One is your Uncle Ray. Do NOT tell Aunt Linda."
)


def main() -> None:
    # Fail loudly rather than submit an entry that breaks the gate:
    # one line, at most 120 characters and 120 UTF-8 bytes.
    if "\n" in ENTRY or len(ENTRY) > 120 or len(ENTRY.encode("utf-8")) > 120:
        raise ValueError(f"entry breaks the 120-character gate: {ENTRY!r}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
