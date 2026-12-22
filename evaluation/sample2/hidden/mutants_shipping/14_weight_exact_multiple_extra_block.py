def quote_shipping(weight_grams: int, distance_km: int, express: bool = False) -> int:
    if weight_grams <= 0 or distance_km <= 0:
        raise ValueError("weight and distance must be positive")
    weight_blocks = (weight_grams + 1000) // 1000
    distance_blocks = (distance_km + 99) // 100
    total = 500 + (weight_blocks - 1) * 300 + 100 + (distance_blocks - 1) * 100
    if express:
        total *= 2
    return total
