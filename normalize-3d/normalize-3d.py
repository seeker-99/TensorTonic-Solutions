import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    v = np.asarray(v, dtype=float)
    x, y, z = v[..., 0], v[..., 1], v[..., 2]
    norm = np.hypot(np.hypot(x, y), z)[..., None]
    return v / np.where(norm == 0, 1, norm)