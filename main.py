#!/usr/bin/env python3
"""Write one line from a houseplant that has given up."""

import os
from pathlib import Path

LINE = (
    "Three leaves left, and you still call me low-maintenance. "
    "A few more Sundays without water and I'll be no-maintenance."
)


def main() -> int:
    # The gate wants exactly one UTF-8 line of 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE

    # Default is the harness path; the env override only helps local tests.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
