# Pricing policy

All amounts are integer cents.

`shop.invoice.build_invoice(lines, coupon=None, express=False)` accepts a sequence of `(sku, quantity)` pairs and returns a dictionary with:

- `gross_cents`: sum of unit price × quantity for every line;
- `discount_cents`: total discount, equal to `gross_cents - goods_cents`;
- `goods_cents`: goods total after all discounts;
- `tax_cents`: tax on goods;
- `shipping_cents`: shipping fee;
- `total_cents`: `goods_cents + tax_cents + shipping_cents`.

The calculation order is:

1. For each line, `gross = unit price × quantity`.
2. A line with quantity at least 5 receives a 10% discount. Round the discount half-up to the nearest cent. Apply it per line.
3. Sum the discounted line totals to get the pre-coupon goods total.
4. If `coupon` is `"SAVE10"`, apply 10% to the pre-coupon goods total, rounded half-up. `goods_cents` is the result.
5. Shipping has a base fee of 500 when `goods_cents` is below 5000, and is free at or above 5000. Express adds 1000. The threshold uses `goods_cents`, after all discounts.
6. Tax is 20% of `goods_cents`, rounded half-up. Shipping is not taxed.

Half-up means that a fraction of exactly one half rounds upward: 202.5 rounds to 203.
