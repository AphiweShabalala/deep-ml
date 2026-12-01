import numpy as np

def svd_2x2(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix.
    
    Args:
        A: 2x2 numpy array
    
    Returns:
        U: 2x2 orthogonal matrix (left singular vectors)
        s: 1D array of singular values
        V: 2x2 matrix (right singular vectors)
    """
    # Your code here
    ATA = A.T @ A
    eigenvalues, V_cols = np.linalg.eigh(ATA)
    idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[idx]
    V_cols = V_cols[:, idx]

    s = np.sqrt(np.maximum(eigenvalues,0.0))
    U = np.zeros((2,2))
    for i in range(2):
        if s[i]>1e-10:
            U[:, 0] = (A @ V_cols[:, 0]) / s[0]
            if s[1] > 1e-10:
                U[:, 1] = (A @ V_cols[:, 1]) / s[1]
            else:
                U[:,1] = np.array(-U[1,0], U[0,0])
        else:
            U = np.eye(2)

    return U,s,V_cols.T
    pass