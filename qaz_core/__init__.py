"""qaz-core: foundational NLP toolkit for the Kazakh language."""

from qaz_core.transliteration import (
    Scheme,
    get_scheme,
    list_schemes,
    to_cyrillic,
    to_latin,
)

__version__ = "0.1.0"
__all__ = [
    "Scheme",
    "get_scheme",
    "list_schemes",
    "to_cyrillic",
    "to_latin",
]
