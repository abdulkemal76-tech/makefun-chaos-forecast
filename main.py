#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry writer (stdlib only).

Writes a single forecast line (max 140 characters) to /output/entry.txt.
The line: a dated, priced, photographable scene from the 2027 crisis —
a neighbour trading her wedding ring for a month of rice.
"""

import os

ENTRY = (
    "March 2027: eggs hit Rp60,000 a kilo, and my neighbour trades her "
    "wedding ring for a month of rice \u2014 she calls it a bargain."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the written file is exactly the entry.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match"


if __name__ == "__main__":
    main()
