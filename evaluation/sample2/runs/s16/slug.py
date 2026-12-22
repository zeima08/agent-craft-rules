"""URL slug generation."""

import re
import unicodedata


def _transliterate(char: str) -> str:
    """Transliterate an accented Latin character to its ASCII base."""
    if ord(char) < 128:
        return char
    decomposed = unicodedata.normalize("NFKD", char)
    stripped = "".join(c for c in decomposed if not unicodedata.combining(c))
    if stripped and all(ord(c) < 128 and c.isalnum() for c in stripped):
        return stripped
    return char


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    transliterated = "".join(_transliterate(char) for char in text)
    return re.sub(r"[^a-z0-9]+", "-", transliterated.lower()).strip("-")
