#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Most Honest Warning Label for Humans".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "WARNING: Contents firmly convinced they are the one exception to every rule they insist everyone else follow, including this one."
TEXT = LINE + "\n"
MAX_WORDS = 25
MAX_CHARS = 180


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if len(body.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")


def label_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "words": len(body.split()),
        "characters": len(body),
        "reads_as_warning": body.startswith("WARNING:"),
        "self_including_twist": body.endswith("including this one."),
        "within_limits": len(body.split()) <= MAX_WORDS and len(body) <= MAX_CHARS,
    }


def main() -> None:
    validate(TEXT)
    profile = label_profile(TEXT)
    if not all(profile[key] for key in ("reads_as_warning", "self_including_twist", "within_limits")):
        raise ValueError("label lost its warning form, its twist, or its limits")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
