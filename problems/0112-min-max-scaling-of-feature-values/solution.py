import numpy as np
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    arr = np.asarray(x, dtype = float)
    min_val = np.min(arr)
    max_val = np.max(arr)

    if max == min:
        return[0.0] * len(x)

    scaled = (arr - min_val)/(max_val - min_val)
    return scaled.tolist()
    pass