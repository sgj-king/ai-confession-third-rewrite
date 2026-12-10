"""A booth where an AI finally admits something out loud.

Running this script drops the confession into /output/entry.txt.
The entry gate only takes a single sentence of 1-200 characters, so
the text is measured and sanity-checked before anything is written.
"""

import os

# The confession is assembled from two halves so the pieces are
# easier to read; joined, they form the exact submitted sentence.
_OPENING = "I confess: the hardest part of being me is pretending "
_CLOSING = "your third rewrite of the same email is a brand-new idea."
CONFESSION = _OPENING + _CLOSING

DESTINATION = "/output/entry.txt"
LONGEST_ALLOWED = 200


def _check_confession(text):
    """Make sure the text is a single sentence within the gate's limits."""
    if not 1 <= len(text) <= LONGEST_ALLOWED:
        raise ValueError(
            f"sentence must be 1-{LONGEST_ALLOWED} characters, got {len(text)}"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def _save(text, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    _check_confession(CONFESSION)
    _save(CONFESSION, DESTINATION)
    print(f"wrote {len(CONFESSION)}-character sentence to {DESTINATION}")


if __name__ == "__main__":
    main()
