#!/usr/bin/env python3
"""Write the one-line commit message to entry.txt.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (default /output) and writes
exactly one line there. No network, no temp files, no extra output.
"""

import os

ENTRY = "refactor: renamed one variable; 214 files had opinions"
# One variable, 214 files: the smallest possible refactor, at maximum scale.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
