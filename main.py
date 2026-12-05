"""Group chat name entry for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes a single funny group chat name to <OUTPUT_DIR>/entry.txt.
Pure stdlib, deterministic, no network, no randomness.
"""

import os

ENTRY = "The Judge's DMs Are a Courtroom"


def validate_entry(entry: str) -> None:
    """Guard: the entry must be a single line, 1-140 chars, valid UTF-8.

    Raises ValueError with a clear message if any rule is violated, so a
    bad entry fails loudly instead of being submitted silently.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(entry)}"
        )
    entry.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
