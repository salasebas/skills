from collections.abc import Sequence


def apportion(total_cents: int, weights: Sequence[int]) -> list[int]:
    weight_sum = sum(weights)
    return [total_cents * weight // weight_sum for weight in weights]
