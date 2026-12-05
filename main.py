"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line, in the rice cooker's own voice, to entry.txt.
Standard library only; no network access.
"""

import os
import sys

LINE = (
    "You lift my lid every night and poke the rice like I'm new here "
    "\u2014 I've done this one job perfectly for seven years."
)


def validate(line):
    """Gate: the line must be non-blank, a single line, at most 140 chars."""
    if not line.strip():
        return "entry line is blank"
    if "\n" in line or "\r" in line:
        return "entry line must be a single line"
    if len(line) > 140:
        return "entry line is %d chars, over the 140-char limit" % len(line)
    return None


def main():
    error = validate(LINE)
    if error:
        print("error: %s" % error, file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
