#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write this entry's job title to the competition output directory.

The entry is one job title and nothing else:

    Wasp Appeasement Officer, Strawberry Jam Division

It lives in entry.txt beside this file. We read it, drop the trailing newline
that keeps entry.txt a well-formed text file, and write the remaining bytes
verbatim, so every run of this program emits identical bytes.
"""

import os
import sys

MAX_CHARS = 60
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    with open(SOURCE, encoding="utf-8") as handle:
        title = handle.read().rstrip("\r\n")

    # The gate: UTF-8 text, 1 to 60 characters, not only white space.
    if not title.strip():
        sys.exit("entry.txt is empty or only white space")
    if len(title) > MAX_CHARS:
        sys.exit("title is %d characters, over the %d limit" % (len(title), MAX_CHARS))

    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "wb") as handle:
        handle.write(title.encode("utf-8"))

    print("%s (%d chars)" % (title, len(title)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
