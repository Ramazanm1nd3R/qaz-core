"""Tests for script detection."""

import pytest

from qaz_core import Script, detect_script, profile_script


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Қазақстан Республикасы", Script.CYRILLIC),
        ("Qazaqstan Respublikasy", Script.LATIN),
        ("Qazaqstan — Қазақстан", Script.MIXED),
        ("2021 :: !!! 🚀", Script.UNKNOWN),
        ("", Script.UNKNOWN),
    ],
)
def test_detect_script(text: str, expected: Script) -> None:
    assert detect_script(text) == expected


def test_profile_counts_letters() -> None:
    profile = profile_script("Qazaq Қазақ")
    assert profile.latin == 5
    assert profile.cyrillic == 5
    assert profile.total_letters == 10
    assert profile.script == Script.MIXED


def test_threshold_ignores_tiny_minority() -> None:
    # One stray Latin letter in a long Cyrillic string stays CYRILLIC.
    text = "Қазақстан Республикасы x"
    assert detect_script(text, mixed_threshold=0.1) == Script.CYRILLIC
