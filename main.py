#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes a compact, repeatable formula for making AI Shorts (hook
template, caption system, retention beat map, tool chain, applied
beat by beat to the example Short "I Let My AI Farm a Testnet While
I Slept") to /output/entry.txt. Deterministic: no network, no
randomness, no clock. Python 3.13 standard library only.

Note: the gate caps the entry at 280 characters, so the formula is
written in dense shorthand. The full, expanded version of the same
formula — with the reasoning behind every lock — lives in README.md.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00 + balance +$X jump, VO \"My AI farmed "
    "while I slept.\" CAPS: word-by-word bold white, yellow $/times. "
    "BEATS: 2-10 logs 02:00/03:30/05:00, 10-20 the failure, 20-28 "
    "balance + tomorrow's Q. TOOLS: ElevenLabs, CapCut, "
    "1080x1920/30fps. Next Short opens on that Q."
)


def main() -> None:
    # Self-check against the competition gate: 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
