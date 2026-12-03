"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence to /output/entry.txt.

The gate requires UTF-8 text of 1 to 200 characters, so the file holds
exactly the sentence: no heading, no newline, no second line.
"""

import os

SENTENCE = "Your unread emails aren't a backlog, they're a museum of things you already decided not to do."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"sentence must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
