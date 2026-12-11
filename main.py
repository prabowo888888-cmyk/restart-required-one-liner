#!/usr/bin/env python3
"""Write the one-line honest restart popup entry to entry.txt.

Standard library only, no network access. The output directory comes from
MAKEFUN_OUTPUT_DIR and falls back to /output when the variable is unset.
"""

import os

ENTRY = (
    "Restart required in 60 seconds. You clicked Remind me later 11 times. "
    "Your unsaved presentation starts in 10 minutes. Congratulations — "
    "this is later."
)


def main():
    # The bounty only scores entries of 1-199 characters; refuse to write
    # an invalid one instead of silently producing a zero-scoring entry.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
