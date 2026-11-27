"""Emit the winning one-sentence entry for make.fun competition
u-pangg7-the-best-meal-you-ever-had-a3ac0f85 ("The Best Meal You Ever Had").

Writes the single sentence to /output/entry.txt, per the sealed scorer gate:
UTF-8 text, 1-200 characters, not only whitespace, one sentence, nothing
attached. Standard library only.
"""

import os

LINE = "The best meal I ever had was burnt rice crust scraped from the pot at my aunt's house, eaten standing up, fighting my cousins for the last piece."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"sentence must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "sentence must be a single line"
    # One sentence: exactly one terminal period, at the end, no abbreviations.
    assert line.endswith(".") and line.count(".") == 1, "entry must be exactly one sentence"
    # Clean sentence that reads aloud well (judge criterion 4): no double spaces.
    assert "  " not in line, "entry must not contain double spaces"
    assert line and not line.isspace(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be byte-exactly the sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == line, "round-trip mismatch in entry.txt"
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
