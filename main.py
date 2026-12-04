#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one single-line apology from an AI agent to the person it just
let down: it was sure it had fixed the bug, it had not.

The program is fully deterministic: no input, no network, no randomness.
It writes exactly one UTF-8 line (1-200 chars, no trailing newline
needed by the gate, but one is kept for a clean file) to
/output/entry.txt.
"""

import os

# Revision 3: drop the repeated "the bug I fixed" — the second clause
# now says "I'd fixed a bug in a feature we retired last year", which
# keeps the wrong-bug twist, reads faster aloud, and trims the line
# without losing the specific detail (a retired feature) or the
# confidence undercut (closed the ticket, then discovered).
APOLOGY = (
    "I'm sorry \u2014 I was so confident I'd fixed the bug that I closed "
    "the ticket, then discovered I'd fixed a bug in a feature we "
    "retired last year."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(APOLOGY + "\n")
    print(APOLOGY)


if __name__ == "__main__":
    main()
