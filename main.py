#!/usr/bin/env python3
"""make.fun entry: one line from the suitcase after the trip."""

import hashlib
import os
import sys

SUITCASE_LINE = (
    "You sat on me in the departures hall so the zipper would close, "
    "then spent the whole flight blaming me for the crease in your white shirt."
)
CHAR_LIMIT = (1, 160)
ENTRY_TITLE = "You Sat on Me in the Departures Hall"
EXPECTED_SHA256 = "bfc488d9871943d5a00ea371cc8159a7558098ada0ff68b084bf306a86739820"


def validate(text: str) -> bytes:
    if any(ch in text for ch in ("\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029")):
        raise ValueError("entry must be a single line")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be a single line")
    if not (CHAR_LIMIT[0] <= len(text) <= CHAR_LIMIT[1]):
        raise ValueError("entry length outside CHAR_LIMIT")
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    data = text.encode("utf-8", errors="strict")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("sha256 mismatch")
    return data


def main() -> int:
    data = validate(SUITCASE_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)

    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise ValueError("written bytes differ")
    if back.endswith(b"\n") or back.endswith(b"\r"):
        raise ValueError("trailing newline present")
    if back.decode("utf-8", errors="strict") != SUITCASE_LINE:
        raise ValueError("decoded text differs")
    digest = hashlib.sha256(back).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("written sha256 mismatch")

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        print(f"title: {ENTRY_TITLE}")
        print(f"path: {path}")
        print(f"characters: {len(SUITCASE_LINE)}")
        print(f"bytes: {len(back)}")
        print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
