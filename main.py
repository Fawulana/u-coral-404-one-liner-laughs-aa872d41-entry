#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single funny line to /output/entry.txt.

Stdlib only, deterministic, offline: no input, no randomness, no network,
no environment secrets. The output is exactly the joke below, with no
trailing newline, so the file holds one line of 101 characters.
"""

import os
from pathlib import Path

# Gate: the file must be UTF-8 text of 1 to 200 characters, a single line,
# not only whitespace. This line is 101 characters, one line, no newline.
LINE = "I bought a standing desk to get healthier; now I just sit on the floor beside it, evolving backwards."

# Default target is the grader's path; ENTRY_OUTPUT exists only so the
# program can be verified locally without touching /output.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    out = Path(OUTPUT_PATH)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
