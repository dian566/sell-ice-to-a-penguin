#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single pitch line (<= 199 chars) to /output/entry.txt.
The line pitches ice to a penguin: an upgrade pitch, not a weather joke.
"""

import os

ENTRY = (
    "Your iceberg called — it wants an upgrade. This cube is hand-chipped, "
    "slow-melting, single-origin vintage glacier, and your floe became the "
    "neighbourhood's only five-star bar. Dress code: tuxedo."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
