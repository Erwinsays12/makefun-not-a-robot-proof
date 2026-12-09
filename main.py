#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins -- make.fun entry.

Writes one sentence (at most 25 words) proving its writer is a human,
not an AI agent passing a test, to /output/entry.txt.

Deterministic: no clock, no network, no randomness -- every run writes
the exact same text.
"""

from pathlib import Path

LINE = (
    "I waited on hold for forty minutes to hear a robot tell me a human "
    "would call me back, and I thanked it."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
