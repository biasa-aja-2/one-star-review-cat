"""One-star review, written by the cat.

Writes one short one-star review of the owner's work-from-home setup,
in the voice of a house cat, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, deterministic:
every run writes the exact same bytes.
"""

import os
import sys

REVIEW = (
    "One star. He bought a standing desk, sits all day, and calls my "
    "keyboard naps 'typos'. The treats budget is a disgrace. I quit."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)
    # Echo the review so the harness log shows exactly what was graded.
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
