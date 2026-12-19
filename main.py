#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "Grandma, I'm an influencer: companies pay me to recommend things "
    "I wouldn't buy, so basically I'm a door-to-door salesman with Wi-Fi."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    assert line, "Grandma is still waiting to hear what you do all day"
    assert line == line.strip(), "no mumbling around the edges, say it plainly"
    assert "\n" not in line and "\r" not in line, "one breath at the kitchen table"
    assert "  " not in line, "Grandma hears double spaces as stuttering"
    assert line[-1] in ".!?", "finish the sentence before she refills your bowl"
    assert "influencer" in line, "name the job grandma has never heard of"
    assert "salesman" in line, "the salesman is the part she will get"
    assert len(line.split()) <= MAX_WORDS, "too long and Grandma stops listening"
    assert len(line) <= MAX_CHARS, "the whole confession must fit on one line"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
