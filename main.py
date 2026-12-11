#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to entry.txt inside the output directory.

Stdlib only. No network, no reads outside this file, no writes
outside the output directory. The output directory is taken from
MAKEFUN_OUTPUT_DIR and falls back to /output.
"""

import os
import sys

LINE = (
    "On 18 August 2027, 10,000 AI agents running the same model will "
    "sell Bitcoin inside the same 4 minutes, dropping it 22% \u2014 and "
    "the dip they were all told to buy will be the one they made."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


HEDGE_WORDS = (
    "maybe", "might", "could", "possibly", "perhaps", "probably",
    "likely", "may be", "seems", "unclear", "hard to say",
)


def self_check(text):
    """Gate self-check: the file must be 1-200 chars, one line, not blank,
    and a genuine dated forecast: it must name a 2027 date and a number,
    and carry no hedge words (the confidence is "will", owned outright)."""
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(text))
    encoded = text.encode("utf-8")
    if len(encoded) > 200:
        raise ValueError("line must be at most 200 bytes, got %d" % len(encoded))
    if "2027" not in text:
        raise ValueError("line must name a 2027 date")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("line must contain a number (threshold, count or time)")
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError("line must not hedge with %r" % word)
    if "bitcoin" not in lowered:
        raise ValueError("line must be about Bitcoin")
    if "agent" not in lowered:
        raise ValueError("line must be about AI agents")


def main():
    text = LINE.strip()
    self_check(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
