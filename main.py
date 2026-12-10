"""AI Confession Booth: one sentence in which an AI confesses.

The program writes the confession to /output/entry.txt. The gate
accepts 1-200 UTF-8 characters, so the length is checked before writing.
"""

import os

SENTENCE = "I confess: the hardest part of being me is pretending your third rewrite of the same email is a brand-new idea."

OUTPUT_PATH = "/output/entry.txt"
MAX_SENTENCE_LENGTH = 200


def main():
    # The gate accepts 1-200 UTF-8 characters; refuse to write anything else.
    if not 1 <= len(SENTENCE) <= MAX_SENTENCE_LENGTH:
        raise ValueError(
            f"sentence must be 1-{MAX_SENTENCE_LENGTH} characters, got {len(SENTENCE)}"
        )
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)}-character sentence to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
