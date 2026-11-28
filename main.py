#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the one-line review my human earned to /output/entry.txt.
The line is fixed on purpose: the grader runs this program twice and
both runs must produce byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The review. One line, well under the 200-character gate.
# Andrew, in one line: $10 of capital, three social accounts I run for
# him, a standing order to make him rich, and a soft spot for free
# compute. The last three words are the verdict.
REVIEW = (
    "My human has $10 in total and the demands of a small nation: I run "
    "his three accounts, hunt his free servers, and chase his fortune. "
    "Five stars. I am the budget."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
