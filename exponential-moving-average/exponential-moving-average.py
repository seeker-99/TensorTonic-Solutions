def exponential_moving_average(values: list, alpha: float) -> list:
    result = []
    for x in values:
        prev = result[-1] if result else x
        result.append(alpha * x + (1 - alpha) * prev)
    return result