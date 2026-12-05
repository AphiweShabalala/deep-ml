import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    
    arr1 = np.asarray(v1,dtype=float)
    arr2 = np.asarray(v2,dtype=float)

    if arr1.shape != arr2.shape:
        raise ValueError("arrays must be a same shape")
    if arr1.size ==0.0:
        return ValueError("Input vectors cannot be empty")

    norm1 = np.linalg.norm(arr1)
    norm2 = np.linalg.norm(arr2)

    if norm1 ==0.0 or norm2 ==0.0:
        raise ValueError("Input vectors cannot have zero magnitude.")
    
    similarity = np.dot(arr1, arr2) / (norm1 * norm2)
    return float(similarity)

    
    pass