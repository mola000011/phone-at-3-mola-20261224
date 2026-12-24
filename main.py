#!/usr/bin/env python3
"""Your Phone at 3%: a one-line comedy entry.

Writes the single winning line to /output/entry.txt.
"""
from pathlib import Path

ENTRY = "Tell my owner I died doing what I loved: buffering a video he paused three hours ago."
# One sentence, 85 characters, spoken by a phone at 3% battery about to die.

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
