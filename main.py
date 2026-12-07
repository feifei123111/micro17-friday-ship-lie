"""The Friday Ship Lie-Off — entry writer for a make.fun micro.

Pure standard library. When run, it drops the entry line into
entry.txt inside $MAKEFUN_OUTPUT_DIR (or /output), character for
character, with nothing appended.
"""

import os

ENTRY = "We'll ship it Friday and hotfix Monday — that's basically a weekend of free QA."
MAX_LEN = 140


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder + os.sep + "entry.txt"


def emit(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main():
    assert len(ENTRY) <= MAX_LEN, f"too long: {len(ENTRY)}"
    assert "\n" not in ENTRY, "single line only"
    path = destination()
    emit(path)
    print(f"saved {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
