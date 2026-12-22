def linear_interpolation(values: list) -> list:
    out = list(values)
    known = [i for i, v in enumerate(out) if v is not None and v == v]
    for a, b in zip(known, known[1:]):
        for i in range(a + 1, b):
            out[i] = out[a] + (out[b] - out[a]) * (i - a) / (b - a)
    return out