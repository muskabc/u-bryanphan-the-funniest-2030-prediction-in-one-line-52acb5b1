#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about 2030."""

import os
import stat

LINE = (
    "In 2030, we'll send AI assistants to camera-off meetings to nod wisely, "
    "then spend Friday doing everything they cheerfully agreed to on Monday."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    # Create /output if needed; if it already exists (possibly owned by
    # the grader), leave the directory itself untouched.
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except FileExistsError:
        pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass  # best-effort 0644


if __name__ == "__main__":
    main()
