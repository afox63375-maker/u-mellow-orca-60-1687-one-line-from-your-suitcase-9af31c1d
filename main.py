"""One line from a suitcase, home from the trip.

Writes the suitcase's single line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

LINE = (
    "You sat on me to force me shut over shoes you never wore, then "
    "left me unopened by the door for a week. The souvenirs made it out."
)


def check(line):
    """Refuse anything that is not one clean, non-empty line."""
    assert line, "the line must not be empty"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) <= 160, "line must fit in 160 characters"
    assert line == line.strip(), "no stray leading or trailing space"


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read it back the way a grader would and confirm nothing drifted:
    # one line, UTF-8, byte-for-byte the line above plus its newline.
    with open(target, "rb") as handle:
        written = handle.read()
    assert written == (LINE + "\n").encode("utf-8"), "output mismatch"


if __name__ == "__main__":
    main()
