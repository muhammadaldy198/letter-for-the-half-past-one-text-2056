"""Spoken checks for the Letter Friend redo11 entry.

The survivor is a reply to a half-past-one text: shoes on at the edge
of the bed, tap tap, sick by morning, then one lesson of saying the
because out loud before money moves.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_TEXT = (
    "Love, I still see your half-past-one text, shoes on at the edge of your "
    "bed: tell me I am not an idiot for buying. I sat there too, phone bright "
    "in my face, tap tap, awake ten minutes, sick by morning. You are not an "
    "idiot. You only wanted not to feel left behind for one night. That is "
    "human, not daft. What I keep now is saying the because out loud before "
    "money moves: because I do not want to feel left behind tonight. Text me "
    "yours whole before you tap buy again, love. Then buy small or sleep, "
    "your call. I will read it back without flinching."
)

BANNED = [
    "drawer", "kitchen floor", "kettle", "count the zeros", "fifty quid",
    "stairs", "brother", "receipt", "two taps", "contract", "tape label",
    "copycat", "copy in chat", "exact name and logo", "green screenshot",
    "supper", "dumb question", "I will not laugh", "test send", "test-send",
    "seed", "screensaver", "middle address", "fifty quid", "fee line",
    "grey fee", "eleven pounds", "two coffees", "bus stop", "get in now",
    "price and the date", "recovery-form", "buy or pass on your head",
    "half-asleep", "phone goes in", "refreshing your first coin",
    "afford to lose", "tuition", "not laugh",
]


def verify_final() -> None:
    assert shipped == FINAL_TEXT
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 700, len(shipped)
    assert len(shipped.encode("utf-8")) == len(shipped)
    assert "\n" not in shipped
    assert shipped.startswith("Love, I still see your half-past-one text")
    assert shipped.endswith("I will read it back without flinching.")
    low = shipped.lower()
    for word in BANNED:
        assert word.lower() not in low, word


def verify_lesson() -> None:
    assert "shoes on at the edge of your bed" in shipped
    assert "tell me I am not an idiot for buying" in shipped
    assert "tap tap, awake ten minutes, sick by morning" in shipped
    assert "You are not an idiot" in shipped
    assert "saying the because out loud before money moves" in shipped
    assert "because I do not want to feel left behind tonight" in shipped
    assert "Text me yours whole before you tap buy again" in shipped


def verify_load_bearing_ending() -> None:
    assert shipped.rsplit(".", 2)[-2].strip().endswith("without flinching")
    downgrade = shipped.replace(
        "saying the because out loud before money moves",
        "thinking it over carefully before money moves",
    )
    assert downgrade != shipped


def verify_run() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run([sys.executable, str(HERE / "main.py")], text=True, capture_output=True)
    assert proc.returncode == 0, proc.stderr
    assert out.read_text(encoding="utf-8") == shipped


if __name__ == "__main__":
    verify_final()
    verify_lesson()
    verify_load_bearing_ending()
    verify_run()
    print("OK", len(shipped))
