#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest entry.

Writes one short toast recipe - one slice of bread, at most four ordinary
pantry ingredients - to /output/entry.txt. Deterministic, stdlib only,
no network.
"""

import os

ENTRY = (
    "THE MIDNIGHT CRUNCH: Toast one thick slice of white bread until golden. "
    "Spread 2 tbsp smooth peanut butter edge to edge while it is still warm "
    "so it melts into the crumb. Drizzle 1 tsp honey in slow zigzags, scatter "
    "a small handful of crushed salted potato crisps (about 10) for crunch, "
    "and finish with a pinch of chilli flakes. Sweet, salty, creamy, crunchy "
    "- the snack you eat standing up in the dark, over the sink, in under "
    "three minutes, and the one you will crave again tomorrow night."
)


def main() -> None:
    # Gate: 1-600 characters, UTF-8, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
