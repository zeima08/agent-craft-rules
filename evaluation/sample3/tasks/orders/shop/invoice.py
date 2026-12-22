"""Invoice total calculation."""

from .catalog import CATALOG
from .discounts import coupon_discount, line_discount
from .shipping import shipping_cost
from .tax import tax_for


def build_invoice(lines, coupon=None, express=False):
    """Return the invoice totals for a sequence of (sku, quantity) pairs."""
    gross_cents = 0
    line_discount_cents = 0

    for sku, quantity in lines:
        line_total = CATALOG[sku] * quantity
        gross_cents += line_total
        line_discount_cents += line_discount(line_total, quantity)

    goods_before_coupon = gross_cents - line_discount_cents
    coupon_cents = coupon_discount(goods_before_coupon, coupon)
    goods_cents = goods_before_coupon - coupon_cents
    discount_cents = line_discount_cents + coupon_cents

    # Historical behavior: the free-shipping threshold was checked before coupons.
    shipping_cents = shipping_cost(goods_before_coupon, express)
    tax_cents = tax_for(goods_cents)

    return {
        "gross_cents": gross_cents,
        "discount_cents": discount_cents,
        "goods_cents": goods_cents,
        "tax_cents": tax_cents,
        "shipping_cents": shipping_cents,
        "total_cents": goods_cents + tax_cents + shipping_cents,
    }
