#!/usr/bin/env python3
"""Grandma's Funniest One-Liner - make.fun entry.

Writes a single line (at most 120 characters): the funniest
message a grandma would send. The line goes to entry.txt inside
$MAKEFUN_OUTPUT_DIR when that variable is set, and is always
printed to stdout as well.
"""

import os
import stat
import sys

LINE = (
    "I left my dentures cooling in your tomato soup, so if you "
    "find teeth, they're mine, not a miracle."
)


def main() -> int:
    """Emit the one-liner to the output file and to stdout."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
