import numpy as np

def angle_between_3d(v: list, w: list) -> float | np.ndarray:
    cos = np.sum(np.multiply(v, w), axis=-1) / (np.linalg.norm(v, axis=-1) * np.linalg.norm(w, axis=-1))
    return np.arccos(np.clip(cos, -1, 1))