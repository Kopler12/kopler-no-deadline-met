"""Write one single-line joke excusing a missed deadline to /output/entry.txt.

The line is a single sentence, under 200 characters, with its punch at the
end. It is written with no trailing newline so the file holds exactly the
line and nothing else.
"""

import os

LINE = "I outsourced the deadline to Future Me, and Future Me just filed for bankruptcy."


def main() -> None:
    # Self-check the gate before writing: 1-200 characters, a single line,
    # not only whitespace, so a future edit cannot silently break the entry.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
