"""Local gate checks for the oversleeping excuse entry."""

from main import ENTRY


def test_entry_fits_gate() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    ENTRY.encode("utf-8")


def test_entry_has_named_numbered_detail() -> None:
    assert "5:45" in ENTRY
    assert "Mochi" in ENTRY
    assert "Greg" in ENTRY
    assert "15-pound" in ENTRY


def test_twist_is_six_words_or_fewer() -> None:
    twist = ENTRY.rsplit(". ", 1)[-1].rstrip(".")
    assert len(twist.split()) <= 6, twist


if __name__ == "__main__":
    test_entry_fits_gate()
    test_entry_has_named_numbered_detail()
    test_twist_is_six_words_or_fewer()
    print(f"OK {len(ENTRY)} chars: {ENTRY}")
