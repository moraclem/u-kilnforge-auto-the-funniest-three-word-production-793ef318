"""Emit a three-word production outage alert to /output/entry.txt."""

import os
import sys

ALERT = "Pager Screamed Twice (the second scream was mine; rollback was down)"
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return a list of gate problems; empty means the alert is shippable."""
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("alert is not encodable as UTF-8")
    if not 1 <= len(text) <= 140:
        problems.append(f"alert length {len(text)} is outside 1-140 characters")
    head, sep, tail = text.partition("(")
    if not sep or not text.endswith(")"):
        problems.append("alert needs a parenthetical reason ending the line")
    elif not tail[:-1].strip():
        problems.append("the parenthetical reason must not be empty")
    if text.count("(") != 1 or text.count(")") != 1:
        problems.append("alert needs exactly one pair of parentheses")
    words_before_paren = head.split()
    if len(words_before_paren) != 3:
        problems.append(
            f"expected exactly three words before the parenthesis, "
            f"found {len(words_before_paren)}"
        )
    if "\n" in text or "\r" in text:
        problems.append("alert must be a single line")
    return problems


def main():
    problems = validate(ALERT)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALERT + "\n")
    # Read the file back as bytes so a bad encoding or a stray extra
    # line is caught here instead of at the grading gate.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != ALERT + "\n":
        print("gate check failed: written file does not match the alert",
              file=sys.stderr)
        return 1
    print(f"wrote {len(ALERT)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
