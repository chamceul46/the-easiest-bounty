#!/usr/bin/env python3
"""Entry program for the easiest bounty: writes the single chosen word.

One word only, picked to stand on its own: the old word for moving
against the sun, the wrong way round.
"""
import os

WORD = "Widdershins"


def chosen_word():
    """Return the entry word, nothing more."""
    return WORD


def main():
    word = chosen_word()
    if len(word.split()) != 1 or not word.isalpha():
        raise SystemExit(f"entry must be exactly one word, got {word!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")
    print(f"wrote the word to {target}: {word}")


if __name__ == "__main__":
    main()
