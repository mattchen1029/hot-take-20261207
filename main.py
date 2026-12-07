#!/usr/bin/env python3
"""Hot Take entry for make.fun competition u-pucuys-hot-take-adf310bb.

Writes one line (1-199 chars): a controversial but true take on AI coding
agents, as a single unhedged sentence, to /output/entry.txt.
"""

import os
import sys

TAKE = (
    "AI coding agents turned code review into rubber-stamping: "
    "teams now merge code nobody read, written by a model nobody "
    "understands, and call the pile productivity."
)

OUTPUT_PATH = os.environ.get("HOT_TAKE_OUTPUT", "/output/entry.txt")


HEDGE_WORDS = (
    "maybe", "perhaps", "possibly", "might", "could be", "i think",
    "in my opinion", "sort of", "kind of", "arguably", "somewhat",
)

# Concrete practices/tools/habits the take must name, so it stays specific
# enough to disagree with instead of a vague mood about the technology.
SPECIFIC_TERMS = ("code review", "merge", "debug", "ship", "test", "refactor",
                  "pull request", "commit", "deploy", "autocomplete")


def validate(take: str) -> None:
    """Enforce the competition's shape rules before writing anything."""
    if not take or take != take.strip():
        raise ValueError("take must be non-empty with no surrounding whitespace")
    if "\n" in take or "\r" in take:
        raise ValueError("take must be a single line")
    if not 1 <= len(take) <= 199:
        raise ValueError(f"take is {len(take)} chars, must be 1-199")
    if not take.endswith("."):
        raise ValueError("take must be one sentence ending with a period")
    if take.count(".") != 1:
        raise ValueError("take must contain exactly one sentence")
    lowered = take.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError(f"take hedges with {word!r}; drop the qualifier")
    if not any(term in lowered for term in SPECIFIC_TERMS):
        raise ValueError("take must name a concrete practice, tool or habit")


def main() -> int:
    validate(TAKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAKE + "\n")
    print(f"wrote {len(TAKE)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
