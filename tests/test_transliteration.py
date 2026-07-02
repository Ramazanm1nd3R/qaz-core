"""Tests for Kazakh transliteration (schemes, forward, reverse)."""

import pytest

from qaz_core import get_scheme, list_schemes, to_cyrillic, to_latin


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
def test_to_latin_known_phrases(cyrillic: str, latin: str) -> None:
    assert to_latin(cyrillic) == latin


@pytest.mark.parametrize(
    ("cyrillic", "latin"),
    [
        ("ә", "ä"), ("ғ", "ğ"), ("қ", "q"), ("ң", "ñ"),
        ("ө", "ö"), ("ұ", "ū"), ("ү", "ü"),
    ],
)
def test_kazakh_specific_letters(cyrillic: str, latin: str) -> None:
    assert to_latin(cyrillic) == latin


def test_uppercase_is_preserved() -> None:
    assert to_latin("ҚАЗАҚ") == "QAZAQ"
    assert to_latin("Қазақ") == "Qazaq"


def test_multichar_expansion_keeps_case() -> None:
    assert to_latin("Яқсы") == "Iaqsy"
    assert to_latin("ц") == "ts"


def test_soft_and_hard_signs_are_dropped() -> None:
    assert to_latin("ъ") == ""
    assert to_latin("ь") == ""


def test_non_cyrillic_passthrough() -> None:
    assert to_latin("Python 3.10 — ok!") == "Python 3.10 — ok!"


def test_empty_string() -> None:
    assert to_latin("") == ""


# --- schemes ------------------------------------------------------------------

def test_registered_schemes() -> None:
    assert set(list_schemes()) == {"kz-2021", "ascii"}


def test_ascii_scheme_strips_diacritics() -> None:
    assert to_latin("Қарағанды облысы", scheme="ascii") == "Qaragandy oblysy"
    assert to_latin("Шымкент", scheme="ascii") == "Shymkent"


def test_unknown_scheme_raises() -> None:
    with pytest.raises(ValueError, match="unknown scheme"):
        to_latin("тест", scheme="klingon")


# --- reverse ------------------------------------------------------------------

def test_to_cyrillic_basic() -> None:
    assert to_cyrillic("Sälem, älem!") == "Сәлем, әлем!"


@pytest.mark.parametrize(
    "cyrillic",
    ["Қазақстан", "Астана", "Алматы", "Тараз"],
)
def test_round_trip_unambiguous_words(cyrillic: str) -> None:
    # Words built only from unambiguous letters survive a full round-trip.
    assert to_cyrillic(to_latin(cyrillic)) == cyrillic


def test_reverse_on_one_way_scheme_raises() -> None:
    assert get_scheme("ascii").reversible is False
    with pytest.raises(ValueError, match="one-way"):
        to_cyrillic("salem", scheme="ascii")
