"""One-line oversleeping excuse for make.fun.

Tournament winner from 24 candidates, judged pairwise on named or
numbered detail, weird escalation, and a closing twist of six words
or fewer. The final line packs three actors into the escalation --
a 5:45 alarm, a defecting cat named Mochi, and Greg, a 15-pound
weighted blanket demanding tribute -- then lands the four-word
twist: I paid in hours.
"""

from pathlib import Path

ENTRY = (
    "My 5:45 alarm rang, Mochi the cat defected, and Greg the "
    "15-pound blanket demanded tribute. I paid in hours."
)


def validate(entry: str) -> str:
    """Return the entry once it provably fits the 120-character gate."""
    assert 1 <= len(entry) <= 120, len(entry)
    assert entry.strip() == entry
    assert "\n" not in entry
    twist = entry.rsplit(". ", 1)[-1].rstrip(".")
    assert len(twist.split()) <= 6, twist
    return entry


def main() -> None:
    validate(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
