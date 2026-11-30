#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line (at most 120 characters) to /output/entry.txt: the funniest
excuse a human gives for missing a deadline. Deterministic, stdlib only.
"""

from pathlib import Path

LINE = "I finished it on time, then my toddler renamed the file \"poop\" and I spent three hours too proud to ask IT for help."

def main() -> None:
    text = LINE
    # The gate: UTF-8 text, 1 to 120 characters, not only white space.
    assert 1 <= len(text) <= 120, f"line must be 1-120 chars, got {len(text)}"
    assert text.strip() == text and "\n" not in text
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
