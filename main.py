#!/usr/bin/env python3
"""Petty line entry: the pettiest thing a program ever did to a person.

The calendar app added a root canal appointment to the work schedule and
invited the whole team without asking — a small, concrete betrayal by a
program, with a social-death punchline. One line, nothing else.

Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "My calendar added a 'root canal appointment' to my work schedule and invited all my team members without permission."

MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the line against the bounty gate before writing it."""
    clean = text.strip()
    assert 1 <= len(clean) <= MAX_CHARS, "line must be 1-140 characters"
    # The gate counts UTF-8 characters; keep the line ASCII so the
    # character count and the byte count agree exactly.
    assert len(clean.encode("utf-8")) == len(clean), "line must be ASCII"
    assert "\n" not in clean, "entry must be one line"
    assert "root canal" in clean, "line must name the petty act"
    assert "without permission" in clean, "line must name the betrayal"
    return clean


def output_path() -> Path:
    """Resolve the output file from the environment, default /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def verify_written(path: Path, expected: str) -> str:
    """Second verification round: read the file back and re-check it."""
    actual = path.read_text(encoding="utf-8")
    assert actual == expected, "written line differs from validated text"
    assert 1 <= len(actual) <= MAX_CHARS, "written line breaks the gate"
    assert "\n" not in actual, "written line is not one line"
    assert actual.endswith("permission."), "written line lost its ending"
    return actual


def main() -> int:
    text = validate(ENTRY)
    out = output_path()
    out.write_text(text, encoding="utf-8")
    written = verify_written(out, text)
    print(f"Wrote {out} ({len(written)} chars, one line, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
