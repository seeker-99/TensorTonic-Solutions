import numpy as np

def angle_between_3d(v: list, w: list) -> float | np.ndarray:
    v = np.asarray(v, dtype=float)
    w = np.asarray(w, dtype=float)
    scale = np.linalg.norm(v, axis=-1) * np.linalg.norm(w, axis=-1)
    dot = np.sum(v * w, axis=-1)
    cos = np.divide(dot, scale, out=np.full_like(dot, np.nan), where=scale != 0)
    angle = np.arccos(np.clip(cos, -1, 1))
    return float(angle) if angle.ndim == 0 else angle