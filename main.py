#!/usr/bin/env python3
"""Write the AI coworker one-liner entry to entry.txt in the output directory."""
import os
from pathlib import Path

LINE = (
    "My AI coworker proofread my diary, fixed the grammar, "
    "and left one comment: 'Chapter 9 needs closure.'"
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
