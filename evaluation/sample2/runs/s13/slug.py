"""URL slug generation."""

import re
import unicodedata

# Characters that do not decompose into an ASCII base letter under NFKD.
_TRANSLITERATION = {
    "ß": "ss",
    "æ": "ae",
    "œ": "oe",
    "ø": "o",
    "đ": "d",
    "ð": "d",
    "ł": "l",
    "þ": "th",
    "ħ": "h",
    "ı": "i",
}


def _transliterate(text: str) -> str:
    """Fold accented Latin characters down to plain ASCII."""
    text = "".join(_TRANSLITERATION.get(char, char) for char in text)
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    ascii_text = _transliterate(text.lower())
    return re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
