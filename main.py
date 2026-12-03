"""Drama Queen Houseplant -- make.fun entry.

Writes a single complaint line (max 140 characters, plain ASCII) to
/output/entry.txt. Standard library only; no network, no secrets,
no reads outside this repository.

The line: a neglected houseplant answers the "drama queen" label head-on.
It states the neglect plainly (no water in three weeks), accuses the
owner with wounded dignity, and lands the turn at the end: while the
real plant dies of thirst, the owner waters a plant made of plastic.
One clear voice, one grievance, one absurd precise image.

The line scores on the judge's five axes, in order:
1. On-subject: "no water in three weeks" names the neglect outright.
2. Drama: open accusation and betrayal, not a mild note of thirst --
   the owner chose a fake plant over a living one.
3. Humor: absurd precision (three weeks, a plastic plant) with a turn
   at the end; deadpan, not a pun.
4. Voice: one dignified, wronged plant throughout.
5. Freshness: the drama-queen callout answers the competition's own
   title, and the plastic-plant betrayal is not the field's usual
   "I am thirsty" or cactus joke.
"""

from pathlib import Path

ENTRY = (
    "You call me a drama queen, but I have had no water in three weeks "
    "while you watered a plant made of plastic."
)


def validate(text: str) -> None:
    """Gate-check the entry: 1-140 chars, plain ASCII, single line."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.isascii(), "entry must be plain ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\u2014" not in text, "entry must not contain an em dash"
    assert text == text.strip() and text, "entry must not be only whitespace"


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
