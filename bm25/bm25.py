import math
from collections import Counter
import numpy as np

def bm25_score(query_tokens: list[str], docs: list[list[str]], k1: float = 1.2, b: float = 0.75) -> np.ndarray:
    """
    Returns a NumPy array with one score per document.
    """
    # Write code here
    k_1 = k1
    n = len(docs)
    df = {}
    idf = {}
    for element in query_tokens:
        df[element] = sum([element in docs[i] for i in range(len(docs))])
        idf[element] = np.log(1 + ((n-df[element] + 0.5)/(df[element] + 0.5)))

    counts = [Counter(d) for d in docs]
    lengths = [len(d) for d in docs]
    avg_dl = sum(lengths)/ n if n !=0 else 1
    
    scores = np.zeros(n)
    for i in range(n):
        for element in query_tokens:
            tf = counts[i][element]
            denom = tf + (k_1* (1 -b + (b*(lengths[i]/avg_dl))))
            scores[i] += (idf[element] * (((k_1+1)*tf)/denom))

    return scores