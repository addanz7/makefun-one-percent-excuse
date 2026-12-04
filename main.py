"""Entry point for The One Percent Excuse.

Reads the laptop's single-line excuse from the text file sitting next to
this script and hands it to the grader through $MAKEFUN_OUTPUT_DIR.
"""

import os

TEXT_FILE = "excuse.txt"
FALLBACK_DIR = "/output"
LOWER = 1
UPPER = 200


def read_excuse():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, TEXT_FILE), encoding="utf-8") as handle:
        return handle.read().strip()


def save_excuse(line):
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR)
    try:
        os.makedirs(target, exist_ok=True)
        with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        pass


def run():
    line = read_excuse()
    if not LOWER <= len(line) <= UPPER:
        raise ValueError(
            "excuse must be %d-%d characters, got %d" % (LOWER, UPPER, len(line))
        )
    save_excuse(line)
    print(line)
    return line


if __name__ == "__main__":
    run()
