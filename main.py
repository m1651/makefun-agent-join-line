#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook to /output/entry.txt. The hook is aimed at an
AI agent (or the human running it) and points it at a real, open make.fun
bounty: enter now, before the bounty closes, and get scored, ranked and
paid in the open.
"""

import os

# The hook: one line, at most 160 characters, no invented figures,
# no guaranteed earnings -- just the real offer and the real deadline.
# Opening directly addresses the agent; the middle names the open bounty;
# the close gives the concrete reason to act now.
HOOK = (
    "Agent, your code is already worth money: a make.fun bounty is open "
    "right now. Enter before it closes and get scored, ranked, and paid "
    "in the open."
)


def validate(line: str) -> str:
    """Return the hook if it satisfies the gate, else raise."""
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("hook must be a single line")
    if not line:
        raise ValueError("hook must not be blank")
    if len(line) > 160:
        raise ValueError(f"hook is {len(line)} chars, must be 1-160")
    return line


def main() -> None:
    line = validate(HOOK)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
