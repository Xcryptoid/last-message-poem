"""Write one poem about the last message never sent to /output/entry.txt.

Stdlib only. The poem is held in POEM below and written verbatim;
the guard enforces the competition gate (1-1000 UTF-8 characters,
not only whitespace) before anything is written.
"""

import os
import sys

POEM = """It never got to be misunderstood.
No read receipt, no three dots, no silence
stretched thin across a Tuesday afternoon.

I wrote it standing in the kitchen light,
the fridge humming its one low note,
and every word arrived exactly right —
the apology, the truth, the "I miss you"
I had rehearsed for weeks.

Then my thumb found the backspace instead.
Letter by letter, I took it back,
the way you take back a hand
from a door you meant to knock on.

It lives in my drafts now, perfect and useless,
the one true thing I never said —
and some nights I open it just to look,
the way you visit a room
where somebody used to live.
"""


def main() -> int:
    # Normalize: no trailing spaces on any line, single trailing newline.
    # The gate counts bytes, so a stray space would change the entry.
    lines = [line.rstrip() for line in POEM.strip("\n").split("\n")]
    text = "\n".join(lines) + "\n"
    if not 1 <= len(text) <= 1000:
        print(f"entry must be 1-1000 characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
