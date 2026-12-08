#!/usr/bin/env python3
"""make.fun Text Mini entry: Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only, deterministic.
"""
import os

ENTRY = (
    "Q4 review: thrives despite management, not because of it. "
    "Watering: sporadic. Light: borrowed. "
    "Morale: photosynthesizing out of spite. "
    "Verdict: alive — barely. Would not recommend this caretaker."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
