"""Write the one unsent text this entry is built around."""

import os
from pathlib import Path

LINE = (
    "mom i saved your 43-second voicemail from march 9 at 9:16 pm on my old "
    "phone and i still play it in the dorm stairwell at 1:30 am when i can't "
    "sleep because nobody there asks why i'm crying over you just saying "
    "eat more and call your dad"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
