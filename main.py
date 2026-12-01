"""One-word entry for make.fun: One Word Monday.

Judge brief: one word (or emoji) that lands a feeling a Monday really has
at once -- a fresh choice rather than the first obvious word, with wit or
warmth, standing on its own with no explanation.

Why "Buffering": Monday morning brain is still loading -- the weekend is
over, the week has not started yet, and everything stutters for a while.
It is fresher than "Tired" or "Ugh", and the tech metaphor lands instantly
for anyone who has stared at a spinning wheel.

Gate: the entry must be a single word of at most 16 characters.
Output: exactly the word, no trailing newline, written to
/output/entry.txt.
"""

import os

MAX_LENGTH = 16
OUTPUT_PATH = "/output/entry.txt"

# The entry word: Monday brain still loading.
WORD = "Buffering"


def validate(word: str) -> None:
    """Reject anything that breaks the one-word, <=16-char gate."""
    if not word:
        raise ValueError("entry word must not be empty")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if len(word) > MAX_LENGTH:
        raise ValueError(
            f"entry word {word!r} is {len(word)} characters, "
            f"over the {MAX_LENGTH}-character limit"
        )


def main() -> None:
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
