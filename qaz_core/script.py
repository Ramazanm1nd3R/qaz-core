"""Detect the writing script of a text so callers can auto-route transliteration.

Kazakh content arrives in Cyrillic, Latin, or a messy mix of both (common in
social media and scraped data). Knowing the dominant script lets a pipeline decide
which direction to transliterate — or flag mixed text for review.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from enum import Enum


class Script(str, Enum):
    CYRILLIC = "cyrillic"
    LATIN = "latin"
    MIXED = "mixed"
    UNKNOWN = "unknown"  # no cased letters at all (digits, punctuation, emoji)


@dataclass(frozen=True)
class ScriptProfile:
    """Per-script letter counts and the dominant :class:`Script`."""

    cyrillic: int
    latin: int
    script: Script

    @property
    def total_letters(self) -> int:
        return self.cyrillic + self.latin


def profile_script(text: str, mixed_threshold: float = 0.1) -> ScriptProfile:
    """Count Cyrillic vs Latin letters and classify the dominant script.

    ``mixed_threshold`` is the minority-share above which text is called MIXED:
    with the default 0.1, anything where the minority script exceeds 10% of the
    letters is MIXED, otherwise it takes the majority script.
    """
    text = unicodedata.normalize("NFC", text)
    cyr = lat = 0
    for ch in text:
        if not ch.isalpha():
            continue
        name = unicodedata.name(ch, "")
        if "CYRILLIC" in name:
            cyr += 1
        elif "LATIN" in name:
            lat += 1

    total = cyr + lat
    if total == 0:
        script = Script.UNKNOWN
    else:
        minority_share = min(cyr, lat) / total
        if minority_share > mixed_threshold:
            script = Script.MIXED
        elif cyr >= lat:
            script = Script.CYRILLIC
        else:
            script = Script.LATIN
    return ScriptProfile(cyrillic=cyr, latin=lat, script=script)


def detect_script(text: str, mixed_threshold: float = 0.1) -> Script:
    """Return just the dominant :class:`Script` for ``text``."""
    return profile_script(text, mixed_threshold).script
