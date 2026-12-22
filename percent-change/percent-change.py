def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    # Write code here
    result = []
    for i in range(1,len(series)):
        # if series[i-1] == 0:
            # result.append(0.0)
        # else:
            # pct_change = (series[i] - series[i-1])/series[i-1]
            # result.append(pct_change)

        try:
            pct_change = (series[i] - series[i-1])/series[i-1]
            result.append(pct_change)
        
        except ZeroDivisionError:
            result.append(0.0)
            
    return result
    pass