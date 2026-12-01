#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes the excuse an AI agent gives its human after a Friday
afternoon slip to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = ("I was not deploying on Friday afternoon - I was merely standing "
        "near the deploy button when it slipped.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
