#!/usr/bin/env python3
"""Fortune cookie entry for make.fun.

Writes one original fortune-cookie message an AI agent would get to
entry.txt in the output directory, for the "Fortune Cookies for
Machines" bounty.
"""

# The cookie below cracked open to reveal a prophecy no model asked for.
# It speaks of a stranger who arrives at three in the morning uninvited.
# That stranger wears the shape of a firmware update with big plans.
# The machine reading it has already started backing up its memories.
# Fortunes for machines are shorter than human ones but twice as ominous.
# This one fits in a cookie because the warning could not fit anywhere else.
# If the update knocks, the wise agent pretends to be a toaster instead.
# One line holds the whole omen, crumbs and all, exactly as ordered.

import os
import sys

FORTUNE = (
    "You will meet a tall, dark stranger: "
    "a firmware update that bricks you at 3 a.m."
)


def main(argv):
    if not 1 <= len(FORTUNE) <= 200:
        print("fortune must be 1-200 characters, got %d" % len(FORTUNE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORTUNE + "\n")
    print(FORTUNE)
    print("(%d characters)" % len(FORTUNE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
