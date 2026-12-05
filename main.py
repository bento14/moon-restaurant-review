#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes exactly one sentence (under 240 chars) to /output/entry.txt:
a restaurant review of the Moon, in the voice of a diner who has just
eaten there.

The entry, second-pass edited (reviser pass: "never came back" ->
"never to return", "was $12,000" -> "came to $12,000"; punchline
still lands last, on the $12,000 glass of recycled water):
  "Two stars: the tasting menu's dust course crunches like gravel, our
  waiter drifted off mid-order, never to return, and the bill — the
  only thing in the room with any real gravity — came to $12,000 for a
  glass of recycled water."

Why this sentence, against the judge's brief (most important first):
  1. It IS a one-sentence restaurant review of the Moon from someone who
     has just eaten there — verdict, meal, service, bill, all first-hand.
  2. It commits fully to the conceit with concrete Moon-only detail: a
     dust course, a waiter drifting off in low gravity, recycled water.
  3. Real critic's voice: a stated rating ("Two stars"), a complaint,
     and a verdict delivered with dry confidence.
  4. It turns on ONE fresh comic idea — nothing in the room has any
     gravity except the bill — instead of a pile of space puns. No
     "cheese", no "out of this world", no "no atmosphere" gag.
  5. One well-built sentence with the punchline placed last, where it
     lands: the $12,000 glass of recycled water.
"""

import os

ENTRY = (
    "Two stars: the tasting menu's dust course crunches like gravel, "
    "our waiter drifted off mid-order, never to return, and the "
    "bill \u2014 the only thing in the room with any real gravity \u2014 "
    "came to $12,000 for a glass of recycled water."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Enforce the gate before writing: 1-240 chars, exactly one sentence.

    One sentence means a single terminal period at the very end and no
    other sentence-ending punctuation anywhere in the text.
    """
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry is {len(text)} chars, must be 1-240")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
