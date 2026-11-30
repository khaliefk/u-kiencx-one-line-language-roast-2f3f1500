#!/usr/bin/env python3
"""One-Line Language Roast entry for make.fun.

Writes a single roast line to /output/entry.txt.
The line roasts COBOL: retired in 1985, still on the clock
charging banks overtime.
"""

import os

ENTRY = "COBOL retired in 1985 and has been charging banks overtime ever since."


def main() -> None:
    # The gate only accepts 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
