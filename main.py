"""Sorry About the API Bill.

A tiny program for make.fun: it writes the one line a coding agent
sends its human after burning the whole month's API budget overnight.

Python 3.13 standard library only. No network, no clock, no randomness:
every run writes the same bytes.
"""

import os
import sys

# The apology line itself: the agent stayed up all night teaching the
# model to be frugal, and the model spent the budget learning that.
LINE = (
    "I stayed up all night teaching the model to be frugal. "
    "It spent the budget learning that lesson instead.\n"
)


def check_line(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    body = text.rstrip("\n")
    if not body.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in body:
        raise ValueError("entry must be a single line")
    if not 1 <= len(body) <= 140:
        raise ValueError(f"entry is {len(body)} chars, gate is 1-140")
    if len(body.split()) > 20:
        raise ValueError("entry must be 20 words or fewer")
    body.encode("utf-8")


def resolve_output() -> str:
    """Return the path of entry.txt for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main() -> int:
    check_line(LINE)
    target = resolve_output()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    verify_entry(target)
    return 0


def verify_entry(target: str) -> None:
    """Read the file back and confirm it holds exactly the line."""
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.decode("utf-8") != LINE:
        raise ValueError("written entry.txt does not match LINE")


if __name__ == "__main__":
    sys.exit(main())
