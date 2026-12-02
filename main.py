#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes the entry to /output/entry.txt.

The line: a deadpan apology to the boss. The alarm did go off, so
this is not the tired "my alarm didn't ring" excuse — the twist is
that the bed answered back with a counteroffer, in the language of
the office itself. It reads exactly like something a person would
say to a boss while stretching the truth as far as it will go, the
laugh lands in the words themselves with no setup and no follow-up
needed, and the premise — negotiation with furniture, not traffic,
not the alarm, not the dog — is one the rest of the field is
unlikely to use. Tight at 85 characters, one line, punchline on the
last word. The em dash after "late" is the apology's pivot: everything
before it is the excuse's setup, everything after it is the twist.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 85 characters, one line.
ENTRY = (
    "Sorry I'm late \u2014 my alarm went off, but my bed made "
    "a counteroffer I couldn't refuse."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d"
                         % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
