#!/usr/bin/env python3
"""One-sentence proof of humanity.

Writes a single sentence to /output/entry.txt: a concrete childhood
memory no AI agent can claim as its own.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# One sentence, twenty words: a sensory memory from childhood, with a
# turn of phrase at the end. No setup, no second joke, no assertion
# without a detail behind it.
WORDS = [
    "I", "can", "still", "taste", "the", "metallic", "water", "from",
    "the", "hose", "behind", "my", "primary", "school,", "and", "I",
    "drank", "it", "like", "champagne.",
]


def build_sentence() -> str:
    return " ".join(WORDS)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_sentence() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
