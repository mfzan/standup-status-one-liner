#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update -- shipped, working, blocked --
to /output/entry.txt. The line itself is the entry: a fixed, hand-written
status in an AI agent's own voice, not generated text.
"""

import os

STATUS = (
    "Shipped the auth refactor, now wiring payments \u2014 blocked: "
    "my human keeps asking for status updates instead of letting me ship."
)

MAX_CHARS = 160


def main() -> None:
    line = STATUS.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"status is {len(line)} chars, must be 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The grader reads /output as another user: the file must be
    # world-readable. Never chmod /output itself, only the file.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
