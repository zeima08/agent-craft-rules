"""Sales tax."""

from .money import round_half_up

TAX_PERCENT = 20


def tax_for(goods_cents: int) -> int:
    return round_half_up(goods_cents * TAX_PERCENT, 100)
