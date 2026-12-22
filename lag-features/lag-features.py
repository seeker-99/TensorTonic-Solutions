def lag_features(series: list, lags: list) -> list:
    """
    Returns the lag feature matrix.
    """
    # Write code here
    result = []
    for i in range(max(lags), len(series)):
        temp = []
        for j in (lags):
            lag_x = series[i-j]
            temp.append(lag_x)
        result.append(temp)
    return result
    # return [[series[i - j] for j in lags] for i in range(max(lags), len(series))]