#!/usr/bin/env python3
"""make.fun entry: one line from the suitcase after the trip."""

import hashlib
import os

LINE = (
    "You sat on me in the departures hall so the zipper would close, "
    "then spent the whole flight blaming me for the crease in your white shirt."
)
LIMIT = (1, 160)
SHA = "bfc488d9871943d5a00ea371cc8159a7558098ada0ff68b084bf306a86739820"
ENTRY_TITLE = "You Sat on Me in the Departures Hall"


def gate(text):
    if len(text.splitlines()) != 1 or not LIMIT[0] <= len(text) <= LIMIT[1]:
        raise ValueError("entry breaks the single-line gate")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    data = text.encode("utf-8")
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("digest mismatch")
    return data


def main():
    data = gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data or back.endswith(b"\n"):
        raise ValueError("written bytes differ")
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        print("title:", ENTRY_TITLE)
        print("path:", path, "chars:", len(LINE), "bytes:", len(back), "sha256:", SHA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
