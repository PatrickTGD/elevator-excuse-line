#!/usr/bin/env python3
"""The elevator explains itself, in first person, in one line."""
import os
import sys

LIMIT = 160

# One petty, specific grudge, and the punchline held to the back half:
# the doors he mashes shut are the doors that stay shut.
LINE = (
    "I stopped between floors 7 and 8 on purpose: the man from 7B "
    "mashes my Close Door button 14 times a ride, so today the doors "
    "stay closed."
)


def main():
    line = LINE
    if "\n" in line or not 1 <= len(line) <= LIMIT:
        print("error: line must be one line of 1-160 chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
