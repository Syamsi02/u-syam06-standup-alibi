"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to entry.txt inside the output directory the grader provides
(MAKEFUN_OUTPUT_DIR, defaulting to ./output for local runs).
"""

import os

ENTRY = "Sorry I missed standup — my cat sat on my laptop, declined the meeting on my behalf, and is now demanding a promotion."


def main():
    # The gate: UTF-8 text of 1 to 180 characters, not only whitespace.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit("entry must be 1-180 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
