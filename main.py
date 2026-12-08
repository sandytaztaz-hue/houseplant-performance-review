"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review a houseplant would give its
caretaker to /output/entry.txt: the plant's own voice, honest about the
watering, the light and the neglect. Standard library only.
"""

import os
import sys

LINE = (
    "Exit interview: lovely light, zero follow-through, and a manager "
    "who Googles 'why is my plant dying' instead of just watering me."
)


def main() -> int:
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199:
        print(f"line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
