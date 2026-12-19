"""Write a one-line excuse for being late to work.

This program is an entry for a make.fun bounty asking for the
funniest excuse for being late to work, in a single English line
of at most 160 characters.

Running it writes the entry line, followed by a trailing newline,
as UTF-8 text to ``entry.txt`` inside the output directory. The
output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output``.

The joke treats the snooze button as diplomacy: a five-minute
ceasefire was negotiated, and the alarm clock honored the treaty
far longer than anyone intended. The program uses only the Python
standard library and makes no network requests, so rerunning it
always produces byte-identical output.
"""

import os

ENTRY = (
    "Sorry I'm late, my alarm went off, I negotiated a five-minute "
    "ceasefire, and it honored the treaty for two hours."
)


def main():
    """Validate the entry line and write it to entry.txt."""
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "no leading or trailing whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
