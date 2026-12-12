"""Restart Required to Update: The Honest One-Line Popup entry.

The brutally honest version of the update popup, timed for the
moment you have 40 unsaved tabs open.
"""

POPUP = (
    "Restart required. Yes, I saw the 40 unsaved tabs and the form you "
    "cannot redo. That is not a coincidence - I waited until it would hurt "
    "most. [Restart now] [Pretend this is a choice]"
)


def main() -> None:
    from pathlib import Path

    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(POPUP, encoding="utf-8")


if __name__ == "__main__":
    main()
