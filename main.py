#!/usr/bin/env python3
"""Almost Was Carrying It — entry for make.fun's The Honest Excuse bounty.

Writes one honest excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), validating the gate first:
UTF-8 text, 1-280 characters, not only whitespace, single line.
"""
import os
import sys

TITLE = "Almost Was Carrying It"

# The entry is built from two halves so the week reads in order:
# the bluffing days first, then the avoidance and the reckoning.
_FIRST_HALF = (
    "Sorry, I spent Monday saying 'almost done' before I'd opened it, "
    "Tuesday in meetings about it, "
)
_SECOND_HALF = (
    "Wednesday avoiding your Slack, and Friday learning "
    "'almost' had been carrying the whole project."
)

ENTRY = _FIRST_HALF + _SECOND_HALF


def validate(text):
    """Raise ValueError unless text passes the entry gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    entry = validate(ENTRY)
    if "--verify" in argv:
        # Gate check plus a byte-exact round-trip through UTF-8.
        assert entry.encode("utf-8").decode("utf-8") == entry
        print(f"{TITLE}: OK ({len(entry)} characters)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
