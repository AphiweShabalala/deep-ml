import numpy as np

def global_avg_pool(x: np.ndarray) -> np.ndarray:
    # Your code here
    x = np.asarray(x, dtype=float)
    if x.ndim == 3:
        return np.mean(x, axis=(0, 1))
    if x.ndim == 4:
        return np.mean(x, axis=(1, 2))
    raise ValueError("Expected a 3D (H, W, C) or 4D (N, H, W, C) array.")
    pass