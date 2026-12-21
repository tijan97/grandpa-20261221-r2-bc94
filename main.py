"""Grandpa's Funniest One-Liner entry.

Writes one short line of comedy to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).
"""

import os

LINE = (
    "I don't need a hearing aid, I hear just fine — "
    "I simply choose which of your mother's sentences deserve a reply."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
