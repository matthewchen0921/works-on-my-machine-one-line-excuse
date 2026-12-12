"""It Works on My Machine: One Line Excuse entry.

Writes one excuse (at most 200 characters) to /output/entry.txt: the
specific confession that follows "it works on my machine" when it
fails everywhere else.
"""

import os

ENTRY = (
    "It works on my machine \u2014 my laptop has DEBUG=true, a 47-day-old "
    "cache and a hand-seeded database; prod, at 9:01 with the client "
    "screen-sharing, rudely had none of them, only users."
)


def main() -> None:
    # The confession names exactly what differed locally (debug flag,
    # stale cache, hand-seeded data) and exactly who watched it fail.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
