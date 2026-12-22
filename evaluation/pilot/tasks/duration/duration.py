"""Utilities for parsing human-readable durations."""

import re

_UNIT_SECONDS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as ``90m`` or ``1h30m`` into seconds."""
    match = re.fullmatch(r"(\d+)([hms])", text)
    if not match:
        raise ValueError(f"invalid duration: {text!r}")
    value, unit = match.groups()
    return int(value) * _UNIT_SECONDS[unit]
