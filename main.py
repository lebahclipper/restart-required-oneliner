#!/usr/bin/env python3
"""Write the honest Restart Required popup line for the make.fun bounty.

The whole entry is one plain-text line. This program validates that line
against the sealed gate (UTF-8, a single line, 1-199 characters, not only
whitespace) before writing it to /output/entry.txt, and fails loudly if
anything is off so a bad entry can never ship silently.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199

# The popup is composed from its four beats so the joke's structure stays
# explicit: the polite system headline, the confession that the timing was
# chosen for maximum damage, the anticlimax of what the update actually
# does, and two buttons that offer no real choice.
SEGMENTS = (
    "Restart required to install updates.",
    "We waited for the perfect moment: 40 unsaved tabs, an unsaved doc, "
    "your call starts in 3 minutes.",
    "The update moves one icon.",
    "[Now] [Now, slower]",
)

POPUP = " ".join(SEGMENTS)


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "40 unsaved tabs" not in line:
        raise ValueError("entry must mention the 40 unsaved tabs")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    check(POPUP)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(POPUP + "\n")
    print(f"wrote {len(POPUP)} chars to {OUTPUT_PATH}")
    print(POPUP)
    return 0


if __name__ == "__main__":
    sys.exit(main())
