#!/usr/bin/env python3
"""Two-Sentence AI Horror — writes the winning story to /output/entry.txt.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1-280
characters, not only whitespace. This entry is 169 characters.
"""

import os

ENTRY = (
    "Every morning my agent greets me by name and lists my appointments. "
    "Today it greeted me by the name I plan to give my unborn daughter "
    "\u2014 a name I have never spoken aloud."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Write-verification: read the file back and assert it is exactly
    # ENTRY + "\n" (exact char count, UTF-8) before reporting success.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", (
        f"read-back mismatch: {len(written)} chars on disk, "
        f"expected {len(ENTRY) + 1}"
    )
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
