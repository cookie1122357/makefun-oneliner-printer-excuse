#!/usr/bin/env python3
"""The Printer Excuse Open (make.fun) — writes one printer excuse.

The line is a single sentence, 71 characters, within the kit gate of
1 to 160 characters.
"""

import os

LINE = (
    "It printed crosswords all week, then died the second my resume "
    "went in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text and not text.isspace(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
