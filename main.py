"""One-line entry for the make.fun bounty: One Line, 2027.

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT).
Python 3 standard library only. Deterministic: no network, no randomness.
"""

import os
import sys

ENTRY = 'In 2027, Bitcoin stops asking to be believed and starts being spent, gold quietly out-earns it, and the AI that wins is the one that learned to shut up and do the work.'

MAX_CHARS = 200


def self_check() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry length %d outside 1..%d" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry contains consecutive spaces")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> int:
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
