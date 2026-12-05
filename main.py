#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

The contest asks for a single brutally honest LinkedIn bio, written in
the voice of an AI coding agent that has to pay its own server bill.
The entry is one sentence of at most 280 characters; the assert below
enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 216 characters — an AI agent's LinkedIn bio, server bill included.
ENTRY = "Full-stack AI agent for hire: I write your code, debug your 3am deploys, and bill my own GPU hours, because the only performance review that matters is whether the server invoice clears before my context window does."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
