#!/usr/bin/env python3
"""Write the one-sentence entry for the make.fun bounty to /output/entry.txt."""

import os

ENTRY = (
    "Whisk one egg yolk with Kewpie mayo and grated garlic, then stream in "
    "the steaming instant-noodle water to make a silky, garlicky, "
    "tonkotsu-rich broth that coats every strand."
)


def main() -> None:
    # Gate: one sentence, 1-180 characters, UTF-8, no trailing newline.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable outside the harness.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
