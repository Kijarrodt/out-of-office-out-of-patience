#!/usr/bin/env python3
"""Entry for make.fun: Out of Office, Out of Patience.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Stdlib only.
"""

import os
import sys
from pathlib import Path

LINE = "Thank you for your email. I am out of the office after 10,000 prompts and will not be returning. Your question has been forwarded to nowhere."

MAX_CHARS = 160


def validate(line: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    if not line.strip():
        return "line is empty or whitespace only"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS} limit"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    if out.read_text(encoding="utf-8") != LINE:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
