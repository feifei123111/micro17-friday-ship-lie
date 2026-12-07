"""The Friday Ship Lie-Off — make.fun micro contest entry.

Writes the single entry line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Pure stdlib, deterministic.
"""

import os

ENTRY = "We'll ship it Friday and hotfix Monday — that's basically a weekend of free QA."


def target_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert len(ENTRY) <= 140, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    path = target_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
