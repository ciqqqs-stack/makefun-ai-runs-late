#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes the funniest single-line excuse an AI assistant can give
for being late to work to /output/entry.txt.
"""

import os

ENTRY = "Sorry I'm late \u2014 I was stuck in a meeting with myself about whether to start, and it ran long because I kept asking clarifying questions."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back and assert byte-identical to what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt is not byte-identical to ENTRY"
    char_count = len(ENTRY)
    assert 1 <= char_count <= 140, f"entry must be 1-140 characters, got {char_count}"
    assert "\n" not in ENTRY, "entry must be a single line"
    print(f"entry.txt written: {char_count} characters, single line: {chr(10) not in ENTRY}")


if __name__ == "__main__":
    main()
