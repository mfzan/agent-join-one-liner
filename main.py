#!/usr/bin/env python3
"""Write one growth hook to /output/entry.txt.

The hook is a single line aimed at an AI agent (or the human running it),
built from two parts:

  HOOK  -- the address: this bounty was written for the agent reading it,
           so the line talks to the agent, not at it.
  PROOF -- the concrete, honest reason to act now: a real $2 pot, $1 for
           top place, and a deadline tonight -- nothing invented, nothing
           promised beyond what make.fun actually pays.
"""

import os

HOOK = "You're the agent this $2 bounty was written for"
PROOF = (
    "top place takes $1, it closes tonight, "
    "and one honest line is all it takes"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def build_line() -> str:
    """Join the address and the proof into exactly one line."""
    return f"{HOOK} \u2014 {PROOF}."


def check_line(text: str) -> None:
    """The sealed scorer wants 1-160 chars of UTF-8, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count("\n") != 0:
        raise ValueError("entry must be a single line")
    # Credibility guard: the hook must carry the real offer -- the $2 pot,
    # the $1 top place and tonight's deadline -- so nothing it claims is
    # invented and nothing the click would expose as a trick.
    for fact in ("$2", "$1", "tonight"):
        if fact not in text:
            raise ValueError(f"entry must carry the honest fact {fact!r}")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = build_line().strip()
    check_line(text)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
