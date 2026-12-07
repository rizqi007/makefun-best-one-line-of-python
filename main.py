#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry.

One line of Python that flattens a nested list of any depth, using
anonymous recursion: a lambda that passes itself to itself as its
first argument, so the flattening function never needs a name — the
outer lambda calls the inner one with itself, and each element is
either recursed into or wrapped in a list. The line is plain UTF-8
text, no trailing newline. Standard library only: no network, no
model, no randomness.
"""

import os

ENTRY = "print((lambda f: f(f, [[1,[2,[3]]],4]))(lambda s, x: [y for i in x for y in s(s,i)] if isinstance(x,list) else [x]))"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
