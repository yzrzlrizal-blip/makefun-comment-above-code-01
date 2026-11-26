#!/usr/bin/env python3
"""The Comment Above the Code.

Writes one funny, painfully honest line — the comment a developer left
above fragile production code — to /output/entry.txt.
"""

import os
import sys

ENTRY = "// I deleted this once. Login broke in a country I have never visited. I restored it, closed the ticket, and never asked why."


def validate(text: str) -> str:
    """Gate the entry the way the sealed scorer will: UTF-8 text of
    1 to 200 characters, not only white space, a single line."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.strip() != text:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)

    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != text:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
