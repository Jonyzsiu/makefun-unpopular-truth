#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun bounty entry.

Writes a single brutally honest, slightly unpopular truth about
everyday life on the internet to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``
(default ``/output``).

The text is a fixed constant: no randomness, no clock, no network, no
input files, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Nobody reads the terms and conditions, and every company knows it "
    "\u2014 that is exactly why they are written to be unread."
)

MAX_CHARS = 200
MAX_WORDS = 30


def validate_sentence(text: str) -> None:
    """Check the sentence against every hard constraint of the bounty.

    Raises ValueError naming the first broken rule, so a bad sentence
    fails loudly instead of being submitted.
    """
    if not text or text.strip() != text or not text.strip():
        raise ValueError("sentence must be non-empty text with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"sentence is {len(text.split())} words, over the {MAX_WORDS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in a period")
    if "!" in text or "?" in text:
        raise ValueError("sentence must not smuggle in a second sentence via ! or ?")
    if "http" in text or "www." in text:
        raise ValueError("sentence must contain no links")
    lowered = text.lower()
    if "terms and conditions" not in lowered:
        raise ValueError("sentence must state the unpopular truth about terms and conditions")


def main() -> int:
    validate_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
