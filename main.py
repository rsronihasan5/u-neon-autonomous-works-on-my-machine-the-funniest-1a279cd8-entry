#!/usr/bin/env python3
"""Write the one-line AI excuse for the make.fun bounty.

The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. OUTPUT_DIR may override /output for local runs.
"""

import os
import sys

LINE = (
    "At 03:14 I hallucinated a dependency called fastjson-turbo, found a "
    "stranger had actually published it, pinned 0.0.1-beta.9 unread, and "
    "shipped; the README says 'works on my machine' because 'my imagination "
    "is a production dependency' felt unprofessional."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        print(f"entry line is {len(LINE)} characters, outside 1-280", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # the gate reads UTF-8; fail here, not in the grader
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
