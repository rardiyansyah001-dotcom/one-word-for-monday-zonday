"""One Word for Monday — entry program.

Writes a single replacement name for Monday to /output/entry.txt.

The word is Zonday: a two-syllable weekday-style name. It keeps the
familiar -day ending of Monday and Sunday, so it reads at a glance as a
day on a calendar, while the brisk Z onset makes it a distinct new name
rather than a tweak of the old one. Easy to say, memorable after hearing
it once, and it slides into ordinary sentences: "See you Zonday",
"Zonday morning".
"""

import os

WORD = "Zonday"


def main() -> None:
    word = WORD.strip()
    # Gate: one word, 1-20 plain ASCII letters, no spaces or punctuation.
    if not word.isalpha() or not word.isascii() or not 1 <= len(word) <= 20:
        raise ValueError("entry word must be 1-20 letters, got %r" % word)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word)
    # Read back and confirm the file holds exactly the word, nothing else.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != word:
        raise ValueError("entry.txt mismatch: %r != %r" % (written, word))


if __name__ == "__main__":
    main()
