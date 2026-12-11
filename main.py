#!/usr/bin/env python3
"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup" bounty.

Writes one line to /output/entry.txt: the brutally honest restart popup.
"""
import os

LINE = (
    "Restart required to install updates — yes, right now, with 40 unsaved tabs "
    "open. 'Remind me later' is decorative; I have already picked tonight, "
    "mid-sentence, and I will not be taking questions."
)

def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
