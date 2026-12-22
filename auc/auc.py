import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    # Write code here
    m = len(fpr)
    auc = 0
    for i in range(m-1):
        auc += ((fpr[i+1]-fpr[i]) * 0.5 * (tpr[i] + tpr[i+1]))
        # y[1:] + y[:-1] pairs each tpr with the next.
    return auc