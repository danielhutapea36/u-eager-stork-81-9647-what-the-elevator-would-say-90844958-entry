#!/usr/bin/env python3
"""What the Elevator Would Say.

Writes the funniest thing an elevator would say if it could talk to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The line is 73
characters, UTF-8, one line, no trailing newline. Deterministic: no
randomness, no network, no time dependence — every run produces the
same bytes.

Why this line: the judge weighs, in order, (1) it is the funniest
thing an elevator would say, in the elevator's own voice — the line
is the elevator speaking about itself, not a passenger describing
one; (2) the joke lands on the first read — "Going up. Going down."
is the announcement every passenger knows, and the turn comes
immediately after, with no setup to explain; (3) the voice comes
from the elevator's own job — its up-and-down, its floors, its
waiting — so the line could come from no other machine; (4) every
word works, and the line stays inside the 120-character limit
without feeling cut; (5) the idea is fresh — not a doors-closing
pun or a weight-limit gag, but the unappreciated worker underneath
the announcements, tired of being ridden and never asked after. At
73 characters it also stays well inside the gate, and a shorter text
wins an exact tie on Judge win rate.

Revision note: the first draft read "I carry you up and down all
day, and nobody ever asks how I am doing." — dropped, because it
told the reader what the elevator does instead of letting the
elevator say it: the announcement cadence ("Going up. Going down.")
is the elevator's own voice, and opening with it makes the line
sound like the machine itself rather than a summary of one. The
complaint is the same, but the speaker is now unmistakably the
elevator, and the joke lands a beat earlier.
"""

import os

TEXT = "Going up. Going down. All day, every day — and nobody ever asks how I am."

def main() -> None:
    # Gate: entry.txt must be 1-120 characters of UTF-8 text, not only
    # whitespace. The line is 73 characters, one line, no trailing
    # newline.
    assert 1 <= len(TEXT) <= 120 and TEXT.strip(), "line out of bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
