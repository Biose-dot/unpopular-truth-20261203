"""One Sentence, One Unpopular Truth — make.fun entry program.

Writes the single winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "Most meetings could have been a 30-second voice note, but your boss scheduled an hour because an empty calendar looks like unemployment."


# Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt; entry is 136 chars, inside the 1-200 char gate.
# Comment-only revision: no logic, constant, or entry text changed below.
def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
