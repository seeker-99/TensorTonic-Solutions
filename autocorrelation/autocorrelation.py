def autocorrelation(series: list, max_lag: int) -> list:
    n = len(series)
    mean = sum(series) / n
    d = [x - mean for x in series]
    var = sum(x * x for x in d)
    if var == 0:
        return [1.0] + [0.0] * max_lag
    return [sum(d[i] * d[i + k] for i in range(n - k)) / var for k in range(max_lag + 1)]