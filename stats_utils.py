def mean(values: list[float]) -> float:
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def variance(values: list[float]) -> float:
    if len(values) < 2:
        raise ValueError("need at least two values")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
