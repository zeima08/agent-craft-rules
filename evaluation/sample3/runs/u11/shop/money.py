"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    sign = -1 if (numerator < 0) != (denominator < 0) else 1
    n, d = abs(numerator), abs(denominator)
    # Integer arithmetic avoids float error and Python's round-half-to-even.
    return sign * ((2 * n + d) // (2 * d))
