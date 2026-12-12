"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

The bounty asks for the familiar "your session has expired, please log
in again" notice rewritten as one line that is as funny and as painful
as possible. The joke here is timing: the system knew an hour ago, said
nothing while the user rebuilt a form from memory, and only spoke up at
the exact moment of Submit -- then called it protection.

Writes the line (158 of at most 199 UTF-8 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, and echoes it with its length so a local
run shows the gate check at a glance.
"""

import os

# The entry itself. Kept as one string so the character count below is
# exactly what lands in entry.txt -- no trailing newline, no padding.
ENTRY = (
    "Please log in again: your session expired an hour ago, but we "
    "waited until you hit Submit on the form you can't reconstruct "
    "to tell you — for your protection."
)

LIMIT = 199
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    """Write ENTRY to entry.txt and report its length against the cap."""
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars, written to {path})")


if __name__ == "__main__":
    main()
