"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes the single naming line to /output/entry.txt, exactly as the
program/v1 harness expects. Deterministic, standard library only.
"""

import os

LINE = (
    "Santa's backup reindeer is Plan B-litzen: antlers polished, "
    "spare nose charged, warmed up since 1823 for Rudolph's first sick day."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "the gate caps the line at 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
