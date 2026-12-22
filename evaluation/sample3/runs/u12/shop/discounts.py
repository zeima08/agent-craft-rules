"""Line and order discounts."""

from .money import round_half_up

BULK_MIN_QUANTITY = 5
BULK_PERCENT = 10
COUPON_CODE = "SAVE10"
COUPON_PERCENT = 10


def line_discount(line_total: int, quantity: int) -> int:
    if quantity < BULK_MIN_QUANTITY:
        return 0
    return round_half_up(line_total * BULK_PERCENT, 100)


def coupon_discount(goods_before_coupon: int, coupon: str | None) -> int:
    if coupon != COUPON_CODE:
        return 0
    return round_half_up(goods_before_coupon * COUPON_PERCENT, 100)
