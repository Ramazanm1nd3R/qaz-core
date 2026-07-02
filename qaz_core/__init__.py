"""qaz-core: foundational NLP toolkit for the Kazakh language."""

from qaz_core.script import Script, ScriptProfile, detect_script, profile_script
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
    "Script",
    "ScriptProfile",
    "detect_script",
    "get_scheme",
    "list_schemes",
    "profile_script",
    "to_cyrillic",
    "to_latin",
]
