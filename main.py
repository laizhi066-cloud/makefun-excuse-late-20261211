"""Funniest One-Line Excuse for Being Late entry: one line, written to /output/entry.txt."""
from pathlib import Path

# One line, 137 chars; the bounty requires one single line of text, at most
# 200 characters: an excuse for being late so funny it deserves to work.
ENTRY = "Sorry I'm late — my smartwatch congratulated me on 10,000 steps before 8 a.m., and I had to walk home to find out where it thinks I went."

def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
