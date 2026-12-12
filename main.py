#!/usr/bin/env python3
"""One-line Yelp review, in the voice of a single pack of instant noodles."""

import os

ENTRY = (
    "2 stars: 2:17am, third packet since Monday, steaming while he types "
    "'almost done' to a boss asleep since 11; I'd quit, except he buys me "
    "in 12-packs."
)


def validate_length(text: str) -> str:
    """Gate check: 1-199 characters and not only whitespace."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def validate_one_line(text: str) -> str:
    """Gate check: exactly one line, encodable as UTF-8."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main() -> None:
    entry = validate_one_line(validate_length(ENTRY))
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
