"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    if numerator < 0:
        return -round_half_up(-numerator, denominator)
    return (2 * numerator + denominator) // (2 * denominator)
