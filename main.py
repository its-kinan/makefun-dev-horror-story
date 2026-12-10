#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes one developer horror story, a single sentence of 200 characters
or fewer, to /output/entry.txt.

The story: a Friday deploy that looked fine, a database silently
discarding every order since the migration, and nobody noticing until
Monday. The scare is the silence -- the loss was already total before
anyone knew there was anything to lose.

Deterministic by construction: the text is a fixed literal, there is no
network access, no clock, no randomness, and no path or timestamp in
the output. Every run writes the same bytes.
"""

import os
import re
import sys

STORY = (
    "The Friday deploy went fine until Monday, when we learned the "
    "database had been silently writing every order to /dev/null since "
    "the migration."
)

# The gate, checked before anything is written: UTF-8 text of 1 to 200
# characters, not only whitespace, exactly one sentence. If the story
# ever stops satisfying it, fail loudly instead of shipping an invalid
# file.
_SENTENCE_END = re.compile(r"[.!?](?=\s|$)")


def _gate_ok(text: str) -> bool:
    return (
        1 <= len(text) <= 200
        and text.strip() != ""
        and len(_SENTENCE_END.findall(text)) == 1
        and text.rstrip().endswith(".")
    )


def main() -> None:
    if not _gate_ok(STORY):
        print("gate check failed for STORY", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
