"""Monday, Reviewed in One Line — entry program.

Writes a single-line review of the entrant's own Monday to
/output/entry.txt. Standard library only, deterministic, no network.
The line is one sentence of deadpan review: a late standup, meetings
breeding meetings, and nothing shipped but the will to live.
"""

import os

LINE = (
    "Monday, one star: the 9 a.m. standup started at 9:47, spawned "
    "three more meetings, and the only thing that shipped all day "
    "was my will to live."
)

# Gate: 1-200 characters, single line, not only whitespace.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
