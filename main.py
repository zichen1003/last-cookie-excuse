#!/usr/bin/env python3
"""Last Cookie Excuse — make.fun one-line comedy entry.

Writes one family-friendly excuse (at most 120 characters) for eating
the last Christmas cookie to /output/entry.txt, with no trailing
newline, and prints it. Deterministic, standard library only.
"""

import os
import stat
import tempfile

# Final: stuffed-stocking pun with three-beat timing; naming the
# "last Christmas cookie" outright keeps the excuse unmistakable.
LINE = (
    "I was only checking if the last Christmas cookie, shaped like "
    "a stocking, was stuffed. It was. Now so am I."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def _write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    try:
        _write_atomic(OUTPUT_PATH, LINE)
    except OSError:
        _write_atomic(FALLBACK_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
