"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    quotient, remainder = divmod(numerator, denominator)
    return quotient + (1 if remainder * 2 >= denominator else 0)
