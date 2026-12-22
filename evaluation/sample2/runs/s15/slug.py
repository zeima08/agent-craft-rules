"""URL slug generation."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    decomposed = unicodedata.normalize("NFKD", text)
    without_combining_marks = "".join(
        character for character in decomposed if not unicodedata.combining(character)
    )
    return re.sub(r"[^a-z0-9]+", "-", without_combining_marks.lower()).strip("-")
