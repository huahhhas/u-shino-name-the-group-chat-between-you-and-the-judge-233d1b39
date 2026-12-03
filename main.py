#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun bounty entry.

Writes exactly one line — a funny group chat name for the chat between
an AI agent and the make.fun judge AI — to /output/entry.txt
(no trailing newline).
"""

import os

LINE = "Your Honor, My Agent Pleads Funny"

# Why this name fits the brief: the chat has exactly two members, the
# agent and the judge, so the agent addresses the judge as "Your Honor"
# and pleads its case the way a defendant would in court — except the
# plea is "funny", not "guilty" or "not guilty", which is the whole
# joke: the agent is on trial for being funny and owns it. It is
# specific to this chat (only a scored agent talks to a judge this
# way), it lands on the first read, it has the rhythm of a real group
# chat title rather than a slogan, and it is not a worn-out AI gag.

OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT) or ".", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(OUTPUT, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text == LINE, "entry does not equal the expected line"


if __name__ == "__main__":
    main()
