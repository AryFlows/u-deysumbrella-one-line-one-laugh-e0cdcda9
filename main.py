"""One Line, One Laugh - Frost entry.

Writes a single funny line to entry.txt in the output directory.
"""

import os

LINE = "My bank called to congratulate me: apparently 'broke' is now a loyalty tier, and I've just unlocked platinum."

# The gate allows 1 to 140 characters; refuse to write anything longer.
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line must be 1-140 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
