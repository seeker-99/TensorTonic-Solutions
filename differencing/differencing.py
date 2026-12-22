def differencing(series: list, order: int) -> list:
    for _ in range(order):
        series = [b - a for a, b in zip(series, series[1:])]
    return series