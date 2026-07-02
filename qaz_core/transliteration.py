"""Kazakh Cyrillic -> Latin transliteration (2021 official alphabet).

Kazakhstan approved a Latin-based alphabet in January 2021. This module maps
Kazakh Cyrillic text to that standard. A few Cyrillic letters inherited from
Russian (ц, щ, ю, я, ...) expand to multiple Latin characters; the soft/hard
signs (ь, ъ) carry no sound and are dropped.

Note: the mapping is intentionally *lossy* in a few places (и and і both map to
``i``), which mirrors the official standard. Fully reversible transliteration is
tracked separately — see :mod:`qaz_core.transliteration` reverse support.
"""

from __future__ import annotations

# Lowercase Cyrillic -> Latin (2021 standard). Uppercase is derived at runtime.
_CYRILLIC_TO_LATIN: dict[str, str] = {
    "а": "a",
    "ә": "ä",
    "б": "b",
    "в": "v",
    "г": "g",
    "ғ": "ğ",
    "д": "d",
    "е": "e",
    "ё": "io",
    "ж": "j",
    "з": "z",
    "и": "i",
    "й": "i",
    "к": "k",
    "қ": "q",
    "л": "l",
    "м": "m",
    "н": "n",
    "ң": "ñ",
    "о": "o",
    "ө": "ö",
    "п": "p",
    "р": "r",
    "с": "s",
    "т": "t",
    "у": "u",
    "ұ": "ū",
    "ү": "ü",
    "ф": "f",
    "х": "h",
    "һ": "h",
    "ц": "ts",
    "ч": "ç",
    "ш": "ş",
    "щ": "şş",
    "ъ": "",
    "ы": "y",
    "і": "i",
    "ь": "",
    "э": "e",
    "ю": "iu",
    "я": "ia",
}


def _match_case(source: str, target: str) -> str:
    """Apply ``source``'s case to the transliterated ``target``.

    Single-letter Cyrillic can expand to several Latin letters (я -> ia). When the
    source is uppercase we capitalize only the first Latin letter (Я -> Ia), which
    is what readers expect at the start of a word.
    """
    if not target or source.islower():
        return target
    return target[0].upper() + target[1:]


def to_latin(text: str) -> str:
    """Transliterate Kazakh Cyrillic ``text`` to the 2021 Latin alphabet.

    Characters with no Kazakh mapping (Latin letters, digits, punctuation,
    whitespace) are passed through unchanged.

    >>> to_latin("Сәлем, әлем!")
    'Sälem, älem!'
    """
    out: list[str] = []
    for ch in text:
        mapped = _CYRILLIC_TO_LATIN.get(ch.lower())
        if mapped is None:
            out.append(ch)  # not a Kazakh Cyrillic letter — leave as-is
        else:
            out.append(_match_case(ch, mapped))
    return "".join(out)
