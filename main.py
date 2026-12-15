"""One believable, funny excuse for missing the 9 AM call, under 120 chars."""

import os
from pathlib import Path

MAX_CHARS = 120

TEXT = (
    "Sorry — a plumber was under my sink at 9, I was holding a bucket, "
    "and my phone was holding its silence."
)

assert "\n" not in TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
