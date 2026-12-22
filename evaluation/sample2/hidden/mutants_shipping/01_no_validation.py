def quote_shipping(weight_grams: int, distance_km: int, express: bool = False) -> int:
    weight_blocks = (weight_grams + 999) // 1000
    distance_blocks = (distance_km + 99) // 100
    total = 500 + (weight_blocks - 1) * 300 + 100 + (distance_blocks - 1) * 100
    if express:
        total *= 2
    return total
