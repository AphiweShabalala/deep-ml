import numpy as np

def max_backward(logits: np.ndarray, dlogit_maxes: np.ndarray) -> np.ndarray:
    """
    Backward pass for row-wise max.

    Args:
        logits: array of shape (N, C) -- input to the forward max
        dlogit_maxes: array of shape (N, 1) -- upstream gradient

    Returns:
        dlogits: array of shape (N, C) -- gradient w.r.t. logits
    """
    logits = np.asarray(logits, dtype=float)
    dlogit_maxes = np.asarray(dlogit_maxes, dtype=float)

    n_rows, n_cols = logits.shape
    max_indices = np.argmax(logits, axis=1)
    mask = np.eye(n_cols, dtype=float)[max_indices]
    return mask * dlogit_maxes
    pass
