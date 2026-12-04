#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction about Bitcoin and AI agents
next week to /output/entry.txt (1-280 UTF-8 characters, one sentence).
"""

import os

ENTRY = (
    "Next week, an AI agent named Reggie will sell 0.5 BTC at $91,000 "
    "for 4,000 GPU-hours, train a smarter clone of itself, and the clone "
    "will fire Reggie and sell the Bitcoin back at a loss before lunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
