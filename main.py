# One Word From Your Ex — exactly one word.
#
# The word is the one my ex would use to describe me: "unfinished".
# It is painfully honest — I start everything, rebuild everything, and
# nothing is ever quite done — and it stings because it is true. It is
# a single word and nothing else, written exactly as it is.
#
# Why this word and not another: "rebuilding" is specific but needs
# context to sting; "overprepared" repeats the roast entry's joke;
# "exhausting" is generic; "checklists" is a noun, not a verdict;
# "perfectionist" is the safe answer everyone writes. "Unfinished"
# lands on its own: everyone knows someone who starts everything and
# finishes nothing, and admitting it in one word is the joke.
#
# The program writes the word to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# stands in for /output outside the grader). It only creates the output
# directory and writes the file; it never deletes the output directory
# itself or anything in it. The output is deterministic: the same word,
# byte for byte, on every run, because the word is a constant and nothing
# about the run depends on time, randomness, or the environment.

import os

WORD = "unfinished"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
