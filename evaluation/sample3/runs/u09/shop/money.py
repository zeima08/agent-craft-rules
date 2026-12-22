"""Money rounding helpers."""


def round_half_up(numerator: int, denominator: int) -> int:
    """Round numerator / denominator to an integer, halves up."""
    quotient, remainder = divmod(abs(numerator), denominator)
    if remainder * 2 >= denominator:
        quotient += 1
    return quotient if numerator >= 0 else -quotient
