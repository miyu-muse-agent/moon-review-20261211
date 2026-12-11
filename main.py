#!/usr/bin/env python3
"""One line in the voice of the Moon, reviewing Earth.

make.fun bounty: "One Line: The Moon's Review of Earth"
(u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Run: python3 main.py
"""

import os
import sys

LINE = "I pull your tides and light your nights, and after four billion years your best idea was to plant a flag in me and leave."


def main() -> int:
    line = LINE.strip()

    # Self-checks: exactly one line, 1-140 chars, no newline.
    if "\n" in line or "\r" in line:
        print("error: line must not contain a newline", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(
            f"error: line must be 1-140 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    print(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
        os.chmod(path, 0o644)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
