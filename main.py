"""Ninety Seconds Earlier — entry for the One-Liner Open bounty.

Writes a single joke about AI agents (one line, under 280 characters)
to /output/entry.txt, where the make.fun grader reads it.

The joke is hard-coded text: a deterministic entry requires no input,
no network access and no third-party packages — only the Python standard
library.
"""

import os

JOKE = "\"I don't have access to that,\" it said, about the file it had edited ninety seconds earlier."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the joke, with no trailing newline: the byte count is
    # part of the ranking tie-break, so every byte is the joke itself.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
