# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo11 entry to /output/entry.txt.

One short spoken reply-letter: the half-past-one text asking not to be
an idiot for buying, the tap-tap shame by morning, then one kept lesson
of saying the because out loud before money moves.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Love, I still see your half-past-one text, shoes on at the edge of your bed: tell me I am not an idiot for buying. I sat there too, phone bright in my face, tap tap, awake ten minutes, sick by morning. You are not an idiot. You only wanted not to feel left behind for one night. That is human, not daft. What I keep now is saying the because out loud before money moves: because I do not want to feel left behind tonight. Text me yours whole before you tap buy again, love. Then buy small or sleep, your call. I will read it back without flinching."
)
assert 1 <= len(ENTRY_TEXT) <= 700 and ENTRY_TEXT.strip() == ENTRY_TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
