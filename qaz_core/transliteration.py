"""Kazakh transliteration with pluggable schemes.

Kazakh text lives in several scripts at once: Cyrillic, the official 2021 Latin
alphabet, and various ASCII-only renderings used in URLs and identifiers. Rather
than hard-code one mapping, this module exposes a small **registry of schemes** so
callers pick a standard by name and new standards can be added without touching
call sites.

    >>> to_latin("Сәлем!")                 # default scheme: kz-2021
    'Sälem!'
    >>> to_latin("Сәлем!", scheme="ascii")  # diacritic-free, slug-friendly
    'Salem!'
    >>> to_cyrillic("Sälem!")               # reverse (kz-2021 only)
    'Сәлем!'

Reverse transliteration is inherently *best-effort*: the forward mapping is lossy
(и and і both become ``i``), so a perfect round-trip is not guaranteed. Schemes
declare whether they support a reverse pass via :attr:`Scheme.reversible`.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass

# --- 2021 official Latin alphabet (forward: Cyrillic -> Latin) ----------------

_KZ_2021_FORWARD: dict[str, str] = {
    "а": "a", "ә": "ä", "б": "b", "в": "v", "г": "g", "ғ": "ğ", "д": "d",
    "е": "e", "ё": "io", "ж": "j", "з": "z", "и": "i", "й": "i", "к": "k",
    "қ": "q", "л": "l", "м": "m", "н": "n", "ң": "ñ", "о": "o", "ө": "ö",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ұ": "ū", "ү": "ü",
    "ф": "f", "х": "h", "һ": "h", "ц": "ts", "ч": "ç", "ш": "ş", "щ": "şş",
    "ъ": "", "ы": "y", "і": "i", "ь": "", "э": "e", "ю": "iu", "я": "ia",
}

# Reverse (Latin -> Cyrillic). Built explicitly to control lossy collisions:
# ``i`` maps back to the native Kazakh ``і``; ``h`` to ``х``; ``e`` to ``е``.
_KZ_2021_REVERSE: dict[str, str] = {
    "şş": "щ", "ts": "ц", "iu": "ю", "ia": "я", "io": "ё",
    "a": "а", "ä": "ә", "b": "б", "v": "в", "g": "г", "ğ": "ғ", "d": "д",
    "e": "е", "j": "ж", "z": "з", "i": "і", "k": "к", "q": "қ", "l": "л",
    "m": "м", "n": "н", "ñ": "ң", "o": "о", "ö": "ө", "p": "п", "r": "р",
    "s": "с", "t": "т", "u": "у", "ū": "ұ", "ü": "ү", "f": "ф", "h": "х",
    "ç": "ч", "ş": "ш", "y": "ы",
}

# --- ASCII scheme (forward only): diacritic-free, safe for slugs / URLs -------

_ASCII_FORWARD: dict[str, str] = {
    "а": "a", "ә": "a", "б": "b", "в": "v", "г": "g", "ғ": "g", "д": "d",
    "е": "e", "ё": "yo", "ж": "zh", "з": "z", "и": "i", "й": "i", "к": "k",
    "қ": "q", "л": "l", "м": "m", "н": "n", "ң": "ng", "о": "o", "ө": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ұ": "u", "ү": "u",
    "ф": "f", "х": "kh", "һ": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "і": "i", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


@dataclass(frozen=True)
class Scheme:
    """A named transliteration standard.

    ``forward`` maps single Cyrillic letters to Latin. ``reverse`` (optional) maps
    Latin sequences back to Cyrillic; when present, ``reversible`` is True.
    """

    name: str
    description: str
    forward: dict[str, str]
    reverse: dict[str, str] | None = None

    @property
    def reversible(self) -> bool:
        return self.reverse is not None

    @property
    def _max_reverse_len(self) -> int:
        return max((len(k) for k in self.reverse), default=1) if self.reverse else 1


_SCHEMES: dict[str, Scheme] = {
    s.name: s
    for s in (
        Scheme("kz-2021", "Official 2021 Latin alphabet", _KZ_2021_FORWARD, _KZ_2021_REVERSE),
        Scheme("ascii", "Diacritic-free ASCII (slugs, URLs, identifiers)", _ASCII_FORWARD),
    )
}

DEFAULT_SCHEME = "kz-2021"


def list_schemes() -> list[str]:
    """Return the names of all registered schemes."""
    return list(_SCHEMES)


def get_scheme(name: str) -> Scheme:
    """Look up a scheme by name, raising a clear error for unknown names."""
    try:
        return _SCHEMES[name]
    except KeyError:
        raise ValueError(
            f"unknown scheme {name!r}; available: {', '.join(_SCHEMES)}"
        ) from None


def _match_case(source: str, target: str) -> str:
    """Apply ``source``'s case to ``target`` (capitalize first letter only)."""
    if not target or source.islower():
        return target
    return target[0].upper() + target[1:]


def _apply(text: str, table: dict[str, str], max_key_len: int) -> str:
    """Longest-match transliteration of ``text`` using ``table``.

    Works in both directions: forward tables have single-character keys, reverse
    tables may have multi-character keys (``ts``, ``şş``), so we greedily try the
    longest key that fits at each position.
    """
    text = unicodedata.normalize("NFC", text)
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        for length in range(min(max_key_len, n - i), 0, -1):
            segment = text[i : i + length]
            repl = table.get(segment.lower())
            if repl is not None:
                out.append(_match_case(segment, repl))
                i += length
                break
        else:
            out.append(text[i])  # nothing matched — pass the character through
            i += 1
    return "".join(out)


def to_latin(text: str, scheme: str = DEFAULT_SCHEME) -> str:
    """Transliterate Kazakh Cyrillic ``text`` to Latin using ``scheme``."""
    return _apply(text, get_scheme(scheme).forward, max_key_len=1)


def to_cyrillic(text: str, scheme: str = DEFAULT_SCHEME) -> str:
    """Transliterate Latin ``text`` back to Kazakh Cyrillic using ``scheme``.

    Raises ``ValueError`` if the scheme does not support a reverse mapping.
    """
    s = get_scheme(scheme)
    if not s.reversible:
        raise ValueError(f"scheme {scheme!r} is one-way and cannot reverse to Cyrillic")
    return _apply(text, s.reverse, max_key_len=s._max_reverse_len)
