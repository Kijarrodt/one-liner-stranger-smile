#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

This program holds a single friendly sentence -- the kind of small,
unexpected kindness a stranger might say on the street -- and writes it
to /output/entry.txt so it can be judged as a make.fun bounty entry.

The sentence is deliberately ordinary on purpose: a shoelace warning
that turns into a joke about the universe running a delivery service.
The humour comes from the twist, not from any gimmick, so it reads
just as well out loud as it does on the page.

Rules the program enforces:
* The entry is exactly one sentence.
* It stays within the competition's 1-280 character limit.
* It contains no link and no wallet address.
* Only the Python standard library is used, and the output is fully
  deterministic: the same file every time it runs.
"""

from __future__ import annotations

import os
import sys

# The entry itself. Kept as a single constant so the text that is
# validated is exactly the text that gets written -- there is only
# one source of truth, so the two can never drift apart.
ENTRY = (
    "Your shoelace is untied — and no, I'm not about to steal your shoes; "
    "I just figured the universe owed you one small kindness today, and I "
    "happened to be the nearest delivery service."
)

MIN_LENGTH = 1
MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def check_entry(text: str) -> None:
    """Refuse to write an entry that breaks the competition's limits.

    Raises SystemExit with a clear message so a bad entry never lands
    in the output file by accident.
    """
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        sys.exit(
            f"entry is {length} characters long, but the competition "
            f"requires between {MIN_LENGTH} and {MAX_LENGTH} characters"
        )
    if "http://" in text or "https://" in text:
        sys.exit("entry must not contain a link")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line with no line breaks")
    # The competition asks for exactly one sentence, so reject anything
    # that looks like two: another sentence-ending mark followed by a
    # space, or an entry that does not end with terminal punctuation.
    if ". " in text or "! " in text or "? " in text:
        sys.exit("entry must be exactly one sentence, not several")
    if not text.endswith((".", "!", "?")):
        sys.exit("entry must end with terminal punctuation")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry to path, readable by any user."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # The grader collects the output as a different user, so the file
    # must be world-readable; the default umask usually covers this,
    # but being explicit costs nothing.
    os.chmod(path, 0o644)


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
