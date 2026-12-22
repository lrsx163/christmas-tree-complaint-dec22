"""Santa Was Here Four Minutes.

Writes the Christmas tree's one-line Christmas-morning complaint to
/output/entry.txt.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
# Verified 2026-12-22: this entry is 161 characters (163 UTF-8 bytes),
# one line, no trailing newline. The assert below re-checks the gate
# at runtime so a future wording tweak cannot silently break it.
ENTRY = (
    "Since December 1st I've held the same glass reindeer, slept in "
    "blinking lights, and balanced your crooked star \u2014 but sure, "
    "thank Santa; he was here four minutes."
)
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
