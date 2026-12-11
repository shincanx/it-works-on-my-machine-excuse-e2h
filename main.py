"""One-line excuse entry for make.fun.

Writes the excuse to entry.txt inside the output directory the
grader provides, so the sealed gate can read exactly one line.
"""

import os
from pathlib import Path

TEXT = (
    "It works on my machine because config.local.json — gitignored since 2023 — "
    "holds the real API key; your clone, like Marco's at 2:14am, only got 'changeme'."
)


def checked_line(text: str) -> str:
    """Return text only if it fits the one-line, 200-character gate."""
    if "\n" in text or not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be one non-blank line of at most 200 characters")
    return text


def main() -> None:
    line = checked_line(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
