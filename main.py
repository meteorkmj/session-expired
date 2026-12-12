"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (<=199 chars) to /output/entry.txt: one line (<=199 chars) rewriting the expired-session notice so the joke lands on its final words: it expired an hour ago, but waited for Submit.
"""

import os

ENTRY = (
    "Please log in again: your session expired an hour ago, but we "
    "waited until you hit Submit on the form you can't reconstruct "
    "to tell you — for your protection."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert len(ENTRY) <= 199, len(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/199 chars)")


if __name__ == "__main__":
    main()
