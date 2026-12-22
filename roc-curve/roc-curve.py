import numpy as np

def roc_curve(y_true: list, y_score: list) -> dict:
    pairs = sorted(zip(y_score, y_true), reverse=True)
    P = sum(y_true)
    N = len(y_true) - P

    fpr, tpr, thr = [0.0], [0.0], [float("inf")]
    tp = fp = 0
    for i, (s, y) in enumerate(pairs):
        tp += y
        fp += 1 - y
        if i == len(pairs) - 1 or pairs[i + 1][0] != s:   # last of a tied group
            fpr.append(fp / N)
            tpr.append(tp / P)
            thr.append(s)

    return {"fpr": fpr, "tpr": tpr, "thresholds": thr}