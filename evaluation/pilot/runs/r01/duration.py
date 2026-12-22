"""Utilities for parsing human-readable durations."""

import re

_UNIT_SECONDS = {"h": 3600, "m": 60, "s": 1}
_DURATION_RE = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(text: str) -> int:
    """Parse a duration such as ``90m`` or ``1h30m`` into seconds."""
    match = _DURATION_RE.fullmatch(text)
    if not match or not any(match.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    total = 0
    for value, unit in zip(match.groups(), ("h", "m", "s")):
        if value is not None:
            total += int(value) * _UNIT_SECONDS[unit]
    return total
