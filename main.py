"""Fix human sleep — funniest patch note.

Entry for the make.fun bounty
u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27.

The patch note: human sleep has been fixed. The joke is the
changelog voice itself — a terse "Fixed:" line for a bug every
human knows: the brain running a full retrospective of your life
at 2:47 a.m. instead of letting you sleep. Specific, unexpected,
and it trusts the reader to get it in one read.

The program writes the single patch-note line to /output/entry.txt.
"""

import os

ENTRY = (
    "Fixed: the brain no longer runs a full retrospective "
    "of your life at 2:47 a.m."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
