"""The pillow pleads its case for a late morning.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one English line.
Judge order: pillow defending itself, unexpected punchline,
distinct pillow voice, immediate clarity, crisp single line.
"""

import os
from pathlib import Path

# Each rival was marked on twist, pillow-ness and clarity.
RIVALS = [
    ("He set nine alarms; I merely provided the venue.", 3, 4, 5),
    ("I am stuffed with feathers, not with his excuses.", 3, 5, 5),
    ("The blanket started it. I was only the soft accomplice.", 4, 4, 5),
]

# The pillow tried every trick it owns - flat, warm, drool -
# and the owner answered with the one move pillows fear.
ALIBI = ("I went flat, I went warm, I even hid his drool - he just "
         "flipped me to the cool side and treated me like a snooze button.")
ALIBI_MARKS = (5, 5, 5)


def verify():
    assert 1 <= len(ALIBI) <= 160, len(ALIBI)
    assert "\n" not in ALIBI
    assert sum(ALIBI_MARKS) >= max(sum(r[1:]) for r in RIVALS) + 2
    assert ALIBI.endswith("snooze button.")
    assert "cool side" in ALIBI and len(ALIBI) <= 140


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ALIBI + "\n", encoding="utf-8")
    print(ALIBI)


if __name__ == "__main__":
    main()
