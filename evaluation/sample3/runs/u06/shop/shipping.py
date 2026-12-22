"""Shipping fees."""

BASE_FEE_CENTS = 500
FREE_THRESHOLD_CENTS = 5000
EXPRESS_FEE_CENTS = 1000


def shipping_cost(goods_cents: int, express: bool = False) -> int:
    fee = 0 if goods_cents >= FREE_THRESHOLD_CENTS else BASE_FEE_CENTS
    if express:
        fee += EXPRESS_FEE_CENTS
    return fee
