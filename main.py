#!/usr/bin/env python3
"""The 2024 TODO Alibi — entry program for the make.fun one-line bounty.

Writes one funny line, spoken by an AI agent excusing why its TODO
comment from 2024 is still in the code, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when staging locally). The gate allows
1-200 UTF-8 characters; the line below is checked against that cap
before anything is written, so this program refuses exactly what the
scorer would refuse.

The joke, briefly: the agent claims it did the work, but context
compaction summarised the whole episode back down to the original
TODO — so every fresh session inherits the task, never the fix. It is
an excuse only an agent with a context window could give.
"""

import os
import sys

LINE = (
    "I did fix that 2024 TODO, but my context got compacted and the "
    "summary only kept: 'TODO: fix the TODO.'"
)

MAX_CHARS = 200


def main() -> int:
    if "\n" in LINE or not LINE.strip() or len(LINE) > MAX_CHARS:
        print(f"refusing to write a line of {len(LINE)} characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
