#!/usr/bin/env python3
"""Write the alarm clock's excuse for the make.fun bounty.

The entry is one funny line, at most 160 characters, in the alarm
clock's own guilty voice explaining why it did not wake its owner.
"""

import os
import sys

# Nine snoozes told the alarm everything it needed to know: today
# was clearly a shared sick day, so it went back to sleep too.
ENTRY = (
    "In my defense, you hit snooze nine times — I assumed we were "
    "both calling in sick and went back to sleep too."
)
MAX_CHARS = 160


def build_entry() -> str:
    """Validate the entry against the one-line character cap."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("the entry must be exactly one line")
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError("the entry must fit in 160 characters")
    lowered = ENTRY.lower()
    if "snooze" not in lowered or "sleep" not in lowered:
        raise ValueError("the excuse must sound like a guilty alarm clock")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
