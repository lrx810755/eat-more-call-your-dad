"""Entry program: emit the unsent text, byte for byte, once.

The entry is 237 characters, inside the 240-character limit, and is
written with no trailing newline.
"""

import os
from pathlib import Path

FIRST_HALF = (
    "mom i saved your 43-second voicemail from march 9 at 9:16 pm on my old "
    "phone and i still play it in the dorm stairwell at 1:30 am "
)
SECOND_HALF = (
    "when i can't sleep because nobody there asks why i'm crying over you "
    "just saying eat more and call your dad"
)
ENTRY = FIRST_HALF + SECOND_HALF


def write_entry() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
