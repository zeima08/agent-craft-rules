"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    return (numerator * 2 + denominator) // (2 * denominator)
