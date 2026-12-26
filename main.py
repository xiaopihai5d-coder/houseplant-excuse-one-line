"""My Houseplant Died, One Sentence: Its Funniest Excuse — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "In my defense, you left a sticky note saying 'water me' on the fridge, "
    "then went to a beach to be watered by an ocean for two weeks."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("🪴💧 " + LINE)


if __name__ == "__main__":
    main()
