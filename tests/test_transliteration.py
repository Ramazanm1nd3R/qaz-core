"""Tests for Kazakh Cyrillic -> Latin transliteration."""

import pytest

from qaz_core import to_latin


@pytest.mark.parametrize(
    ("cyrillic", "latin"),
    [
        ("Сәлем, әлем!", "Sälem, älem!"),
        ("Қазақстан Республикасы", "Qazaqstan Respublikasy"),
        ("Ұлы дала", "Ūly dala"),
        ("Ғылым ордасы", "Ğylym ordasy"),
        ("Абай Құнанбайұлы", "Abai Qūnanbaiūly"),
    ],
)
def test_known_phrases(cyrillic: str, latin: str) -> None:
    assert to_latin(cyrillic) == latin


@pytest.mark.parametrize(
    ("cyrillic", "latin"),
    [
        ("ә", "ä"),
        ("ғ", "ğ"),
        ("қ", "q"),
        ("ң", "ñ"),
        ("ө", "ö"),
        ("ұ", "ū"),
        ("ү", "ü"),
    ],
)
def test_kazakh_specific_letters(cyrillic: str, latin: str) -> None:
    assert to_latin(cyrillic) == latin


def test_uppercase_is_preserved() -> None:
    assert to_latin("ҚАЗАҚ") == "QAZAQ"
    assert to_latin("Қазақ") == "Qazaq"


def test_multichar_expansion_keeps_case() -> None:
    # я -> ia, uppercased only on the first Latin letter
    assert to_latin("Яқсы") == "Iaqsy"
    assert to_latin("ц") == "ts"


def test_soft_and_hard_signs_are_dropped() -> None:
    assert to_latin("ъ") == ""
    assert to_latin("ь") == ""


def test_non_cyrillic_passthrough() -> None:
    assert to_latin("Python 3.10 — ok!") == "Python 3.10 — ok!"


def test_empty_string() -> None:
    assert to_latin("") == ""
