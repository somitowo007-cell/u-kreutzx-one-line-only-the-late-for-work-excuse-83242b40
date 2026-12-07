"""Late-for-Work Excuse entry: one line excusing being late to work.

The program writes a single line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late \u2014 my bed staged a hostile takeover this morning and only released me after the snooze treaty expired."


def main():
    # One line, no traffic/alarm/flat-tyre cliche: the excuse itself is the entry.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
