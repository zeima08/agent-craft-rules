"""URL slug generation."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    decomposed = unicodedata.normalize("NFKD", text)
    without_accents = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "-", without_accents.lower()).strip("-")
