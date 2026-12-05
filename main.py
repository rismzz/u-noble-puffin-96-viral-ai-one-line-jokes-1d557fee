#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes one original one-line joke (1-280 chars) to /output/entry.txt
and prints it to stdout. Deterministic, stdlib only, no network: the
joke is baked in at build time (5 Dec 2026 ~23:3x WIB).
"""

import os

LINE = (
    "I asked my AI for a one-line joke; it said, 'You're the setup, "
    "I'm the punchline — and the subscription is the joke.'"
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars"
    assert "\n" not in text, "must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
