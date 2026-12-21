import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    T = np.asarray(T, dtype=float)
    points = np.asarray(points, dtype=float)
    return points @ T[:3, :3].T + T[:3, 3]