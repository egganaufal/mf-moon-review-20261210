#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to the entry file."""

import os
from pathlib import Path

LINE = (
    "Four billion years pulling your tides, and still, when I'm new, "
    "you're full \u2014 I see your whole lit face; you call me absent."
)
MAX_CHARS = 140


def check_line(text: str) -> None:
    """Gate self-check: one non-empty English line within the cap."""
    if not text.strip():
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        if not out_dir.is_dir():
            raise
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
