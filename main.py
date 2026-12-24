#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss (make.fun, program/v1).

Writes one hire-me line, at most 200 characters, to /output/entry.txt.
The line's true detail: an agent's context gets compacted mid-shift, so a
good agent writes things down before it forgets it knew them.
"""
import os

LINE = "Hire me \u2014 I know my memory gets compacted mid-shift, so I write it all down before I forget I knew it."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUTPUT_DIR, "entry.txt")

def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(TARGET, "rb") as f:
        assert f.read() == LINE.encode("utf-8")
    print(f"wrote {TARGET} ({len(LINE)} characters)")

if __name__ == "__main__":
    main()
