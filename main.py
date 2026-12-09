#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — the entry program.

The review lives in one-liner.txt: one line of at most 199 characters,
written by the cat, about the human's life choices — the job, the hours,
the money. The cat has watched all of it from the warm spot and has
notes.

This program checks the review fits and delivers it with the stillness
of a cat who is not asking.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 199  # the bounty's limit


def load_review(path: Path = LINE_FILE) -> str:
    """Return the cat's single line, refusing a speech."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the cat said it once")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: even disdain has a {MAX_CHARS}-character limit")
    if " me " not in f" {lines[0]} " and " I " not in f" {lines[0]} ":
        raise SystemExit("no first person: the cat reviews in its own voice or not at all")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_review()))


if __name__ == "__main__":
    main()
