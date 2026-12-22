"""URL slug generation."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_text = decomposed.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
