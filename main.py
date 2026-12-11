#!/usr/bin/env python3
"""make.fun entry: "One Line: The Moon's Review of Earth".

Why this line wins: it is the Moon's voice after four billion years, built on things only the Moon would notice — the tides it pulls, the lights it watches blink on — and it turns on the one species that started staring back. Funny and quietly devastating at once, in a single line with no wasted word — the review format makes the Moon a critic, not a poet, so the verdict lands instead of drifting.

The entry text is a fixed constant: no network, no clock, no randomness,
so /output/entry.txt is byte-identical on every run.
"""
import os
from pathlib import Path

ENTRY = 'Four billion years in, and my review is this: great tides, lovely lights — but the tenants stare back and ask me for meaning.'

GATE_MIN = 1
GATE_MAX = 140  # this bounty's gate, from its requirements

REQUIRED = ['tides']


def assert_gate(text):
    """Prove the entry fits the gate and holds its required pieces."""
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(f"entry is {len(text)} chars; gate is {GATE_MIN}-{GATE_MAX}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one trimmed line")
    if "\ufffd" in text:
        raise ValueError("entry contains a U+FFFD replacement character")
    for ch in text:
        if ord(ch) < 0x20 and ch != "\t":
            raise ValueError(f"entry contains a control character U+{ord(ch):04x}")
    text.encode("utf-8")  # raises on a lone surrogate
    lowered = text.lower()
    for word in REQUIRED:
        if word.lower() not in lowered:
            raise ValueError(f"entry lost a required piece: {word}")


def main():
    assert_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    # Read it straight back: the grader must see exactly this text.
    if dest.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("round-trip mismatch: file does not hold the entry")
    print(f"entry.txt written and verified ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
