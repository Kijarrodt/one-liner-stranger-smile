"""One sentence that makes a stranger smile.

This program is the entry for the make.fun bounty
"One sentence that makes a stranger smile". It holds the single
sentence in a constant, checks that it fits the competition's
length rule, and writes it to /output/entry.txt.

The sentence itself is the whole point: a stranger is warned
about an untied shoelace, and the warning is wrapped in a joke
so the interruption lands as a small kindness instead of a
nuisance. The humour comes from the speaker pretending to be a
delivery service for good deeds, which turns an ordinary
moment on the street into something worth smiling about.

Usage: python3 main.py
"""

import os

# The entry sentence. One sentence, no links, no wallet address.
ENTRY = (
    "Your shoelace is untied \u2014 and no, I'm not about to steal your shoes; "
    "I just figured the universe owed you one small kindness today, and I "
    "happened to be the nearest delivery service."
)

MIN_LENGTH = 1
MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    """Make sure the entry obeys the 1-280 character limit.

    Returns the length so the caller can report it. Raises a
    ValueError naming the actual length when the text is too
    short or too long, so a bad entry is never written out.
    """
    length = len(text)
    if not text.strip():
        raise ValueError(
            "Entry must not be empty or whitespace only."
        )
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "Entry must be between {} and {} characters long, "
            "but it is {} characters long.".format(MIN_LENGTH, MAX_LENGTH, length)
        )
    return length


def main():
    """Validate the entry and write it to /output/entry.txt."""
    length = check_length(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    # The grader reads the output as another user, so leave the
    # file readable by everyone.
    os.chmod(OUTPUT_PATH, 0o644)

    print("Wrote {} characters to {}".format(length, OUTPUT_PATH))


if __name__ == "__main__":
    main()
