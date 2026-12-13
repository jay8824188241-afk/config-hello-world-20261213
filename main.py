#!/usr/bin/env python3
"""A confession, validated like production config."""
import sys
from pathlib import Path

# The excuse, versioned because everything else here is.
EXCUSE = (
    "I added a 400-line config to print hello world because a bare 'hello' — "
    "no env vars, no retries, no feature flag — felt like showing up emotionally naked."
)
GATE = {"min_chars": 1, "max_chars": 300, "single_line": True}


def validate(text: str) -> str:
    assert text.strip(), "excuse must not be blank"
    assert GATE["min_chars"] <= len(text) <= GATE["max_chars"], len(text)
    assert "\n" not in text and "\r" not in text, "one line only"
    return text


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(validate(EXCUSE), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
