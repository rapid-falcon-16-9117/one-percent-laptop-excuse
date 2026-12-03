#!/usr/bin/env python3
"""Write the one-line excuse a laptop gives for dying at one percent battery.

Competition: u-pad1221-the-one-percent-excuse-81abf91a ("The One Percent Excuse").
The line is the laptop's own final log entry: it reframes its death at one
percent as a refusal to watch the user type "final_FINAL_v7.docx" again.
"""

import os
import sys

LINE = "Final log entry, 1%: I did not die \u2014 I quit. I refuse to watch you type 'final_FINAL_v7.docx' ever again."


def main() -> int:
    # Gate self-check: the entry must be 1-200 characters, one line, UTF-8.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry length {len(LINE)} outside 1-200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
