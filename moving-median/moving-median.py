def moving_median(values: list, window_size: int) -> list:
    k = window_size
    return [(w[(k - 1) // 2] + w[k // 2]) / 2
            for w in (sorted(values[i:i + k]) for i in range(len(values) - k + 1))]