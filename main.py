"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single one-line joke about a phone dying at 1% battery to
/output/entry.txt. Pure standard library, no network, deterministic:
the same bytes on every run.
"""

import os

ENTRY = "That last 1% is a liar: it survives an hour of scrolling, then dies the second I open Maps."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text):
    """Self-validate the entry before writing.

    Gate: UTF-8 text, 1-140 characters, not whitespace-only,
    exactly one line, and no control characters (other than the
    tab/newline handling above, newlines are already rejected).
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any((ord(c) < 32 and c not in "\t\n\r") or ord(c) == 127 for c in text):
        raise ValueError("entry must not contain control characters")
    return True


def main():
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
