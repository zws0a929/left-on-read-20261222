#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Scores a handful of candidate excuses and writes the single best
sentence (at most 240 characters) to the entry file.
"""

import os
import stat


# Each candidate: (sentence, believability, twist) on a 0-10 scale.
CANDIDATES = [
    (
        "I did see it \u2014 I opened it to reply, got ambushed by my cat "
        "sitting on my phone, and by the time I escaped, answering felt "
        "less like texting and more like filing a late tax return.",
        9,
        10,
    ),
    (
        "I read it in the shower, composed a perfect reply in my head, "
        "and then my brain filed it under 'sent' with the same confidence "
        "it files dreams under 'definitely happened'.",
        8,
        7,
    ),
    (
        "My phone died at 1%, I plugged it in, and then I respected your "
        "message so much that I waited for a moment worthy of it, which "
        "turned out to be never.",
        7,
        6,
    ),
    (
        "I left you on read because I was driving, then I parked, then "
        "I forgot, then I remembered at 3 a.m. and decided a reply then "
        "would raise more questions than silence.",
        9,
        5,
    ),
]



def score(sentence, believability, twist):
    """Reward the 140-200 character sweet spot; reject overlong lines."""
    if len(sentence) > 240:
        return -1
    length_bonus = 5 if 140 <= len(sentence) <= 200 else 0
    return believability * 2 + twist * 3 + length_bonus


def pick_best(candidates):
    """Deterministic winner: highest score, earliest candidate on ties."""
    best = None
    best_score = -1
    for sentence, believability, twist in candidates:
        value = score(sentence, believability, twist)
        if value > best_score:
            best, best_score = sentence, value
    return best



def write_entry(sentence):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(sentence + "\n")
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR
                     | stat.S_IRGRP | stat.S_IROTH)  # 0644
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")



def main():
    sentence = pick_best(CANDIDATES)
    assert sentence is not None and len(sentence) <= 240
    path = write_entry(sentence)
    print(f"wrote {len(sentence)} chars to {path}: {sentence}")


if __name__ == "__main__":
    main()
