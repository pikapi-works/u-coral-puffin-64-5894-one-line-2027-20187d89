#!/usr/bin/env python3
"""Entry program for make.fun bounty "One Line, 2027". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

A bold, falsifiable 2027 call: gold doubles to $7,600 (from about $3,800)
while Bitcoin never retakes $60,000 - the AI age crowns the oldest money.
"""
from pathlib import Path

TEXT = (
    "In 2027, gold doubles to $7,600 while Bitcoin never retakes $60,000 — "
    "the AI age crowns the oldest money, not the newest.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
