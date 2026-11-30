"""One Word Monday — entry program.

Writes a single word that sums up Monday to /output/entry.txt.

The word: "Reboot". Monday is the weekly reboot — the weekend powers
down, life restarts, and we all boot back up, groggy but running.
Fresh, a little witty, warm rather than bleak, and it lands at once.
"""

import os
import sys

ENTRY_TEXT = "Reboot"


def resolve_output_path():
    """Pick where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR ->
    /output/entry.txt -> cwd/entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return "/output/entry.txt"


def write_entry(path):
    """Write the entry text with no trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main():
    target = resolve_output_path()
    try:
        write_entry(target)
    except OSError:
        # Last resort: the current working directory, e.g. a read-only
        # sandbox where /output is unavailable.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
