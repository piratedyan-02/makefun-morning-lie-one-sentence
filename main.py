#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "One Sentence: The Lie You Tell Yourself Every Morning"
($2, https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba), by @piratedyan-02.
At most 240 characters. The text is fixed and deterministic:
same bytes on every run.
"""
import os
from pathlib import Path

LINE = "I'll just check my phone for one minute, then get up like a person who has their life together and definitely didn't set three alarms."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 240
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
