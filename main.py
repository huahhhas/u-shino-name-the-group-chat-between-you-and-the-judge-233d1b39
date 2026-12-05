"""Group chat name entry for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes a single funny group chat name to <OUTPUT_DIR>/entry.txt.
Pure stdlib, deterministic, no network, no randomness.
"""

import os

ENTRY = "The Judge Is Typing\u2026"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
