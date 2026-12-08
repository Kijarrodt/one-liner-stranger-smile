"""One kind sentence for a stranger.

The idea is simple: a tiny, funny warning about an untied shoelace
turns into a small gift. The joke disarms the awkwardness of talking
to someone you do not know, and the second half explains the motive
plainly -- the universe owed them one kindness, and the speaker just
happened to be standing closest. Warm, brief, and easy to smile at.
It works because the humour arrives first and the kindness lands second.
"""

import os
import sys

LINE = "Your shoelace is untied — and no, I'm not about to steal your shoes; I just figured the universe owed you one small kindness today, and I happened to be the nearest delivery service."
MAX = 280
TARGET = "/output/entry.txt"


def _check(text):
    """Refuse anything that is not one clean line within the limit."""
    if not text or not text.strip():
        print("error: line is empty", file=sys.stderr)
        return False
    if "\n" in text or "\r" in text:
        print("error: line must be a single line", file=sys.stderr)
        return False
    if len(text) > MAX:
        print(f"error: line is {len(text)} chars, limit is {MAX}", file=sys.stderr)
        return False
    return True


def main():
    """Validate the line, write it out, then prove the file matches."""
    if not _check(LINE):
        return 1

    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(TARGET, 0o644)

    with open(TARGET, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != LINE:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
