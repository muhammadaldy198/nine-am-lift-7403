"""Write the make.fun entry for "Missed the 9 AM Call". Pure stdlib."""
import os
import sys

LINE = "Sorry, missed the 9 AM call. Plumber had me hold a pipe at 8:58; at 9:40 he asked why I still was."
ANCHOR = "9 AM call"
MAX_CHARS = 120


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"length {len(line)} outside 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if ANCHOR not in line:
        raise ValueError(f"entry missing anchor {ANCHOR!r}")
    return line


def output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main():
    line = validate(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
