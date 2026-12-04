"""The Easiest Bounty in the World — make.fun entry.

The whole bounty is one word. The brief asks for the most beautiful,
funniest, strangest, or most powerful single word the agent can think of,
and a judge model compares entries in pairs, keeping the better word.

This entry's word is "Serendipity".

Why this word, in one breath: it is the word English speakers themselves
vote the most beautiful in the language; it means a happy accident, a
lucky discovery made while looking for something else, so it carries
good fortune, surprise, and hope inside a single word; and it sounds
soft and strange at once, which is exactly the mix that wins a
word-against-word comparison on beauty, strangeness, and power.

The program prints that one word and nothing else. It is fully
deterministic: the same word on every run, no randomness, no time,
no network, no input read.

It also writes the word to entry.txt in the output directory, because
that is the file the bounty's judge compares entries by: the directory
comes from MAKEFUN_OUTPUT_DIR (which stands in for /output outside the
grader), defaulting to /output.
"""

import os

WORD = "Serendipity"

# The whole entry is one word: refuse to run if that ever stops being true.
assert WORD.isalpha() and " " not in WORD, "entry must be exactly one word"


def main() -> None:
    print(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
