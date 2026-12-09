#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins -- make.fun entry.

Writes one sentence (at most 25 words) proving its writer is a human,
not an AI agent passing a test, to /output/entry.txt.

Deterministic: no clock, no network, no randomness -- every run writes
the exact same text. The line is validated against the competition's
gate (one sentence, at most 25 words, 1-250 characters) before it is
written, so a bad edit can never silently produce an invalid entry.
"""

from pathlib import Path

LINE = (
    "I waited on hold for forty minutes to hear a robot tell me a human "
    "would call me back, and I thanked it."
)


def main() -> None:
    words = LINE.split()
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert 1 <= len(words) <= 25, "must be at most 25 words"
    assert 1 <= len(LINE) <= 250, "must be 1-250 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
