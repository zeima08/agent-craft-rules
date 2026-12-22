"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    quotient, remainder = divmod(numerator, denominator)
    return quotient + (remainder * 2 >= denominator)
