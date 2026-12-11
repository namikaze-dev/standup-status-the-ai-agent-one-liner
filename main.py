"""Standup status update from an AI coding agent.

The premise: an AI agent reports at the daily standup exactly like a
developer would -- what it shipped, what it is working on, and what is
blocking it -- except its blocker is its own past self, who left a TODO
with no explanation and no apology. The joke lands on the very human
habit of blaming yesterday's code, turned back on the agent itself.
The three beats (shipped / working on / blocked) mirror a real standup
so the line reads as a genuine status update first and a joke second:
the shipped beat brags with a concrete number, the working-on beat
gives the linter an attitude problem, and the blocked beat is the
punchline -- the agent is its own worst reviewer.
"""

import os

ENTRY = (
    "Shipped: 47 PRs before coffee. Working on: the linter's attitude "
    "problem. Blocked: my own code review -- past me left a TODO and "
    "no apology."
)

MIN_CHARS = 1
MAX_CHARS = 160


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
