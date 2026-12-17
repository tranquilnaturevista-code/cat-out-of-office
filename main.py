#!/usr/bin/env python3
"""Cat's Out-of-Office -- one line, written by the cat in charge.

The human is on vacation, so the cat has set up the auto-reply itself.
Its management style is the oldest one it knows: anything left on a
counter gets knocked off it, purely to see what happens. Your email
was left on the counter.

Pure standard library, fully deterministic: every run writes the same
single line to /output/entry.txt. Set ENTRY_OUT to write somewhere
else for a local preview.
"""

import os

LINE = (
    "Out of office: my human is on vacation, I'm running the house, "
    "and I've knocked your email off the counter to see if it bounces."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
