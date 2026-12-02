import numpy as np

def cramers_rule(A, b):
    # Your code here
    A = np.asarray(A, dtype=float)
    b = np.asarray(b,dtype=float)

    det_A = np.linalg.det(A)
    if np.isclose(det_A,0.0):
        return -1
  
    n = len(b)
    x = np.zeros(n, dtype=float)

    for i in range(n):
        A_i = A.copy()
        A_i[:,i]=b
        x[i] = np.linalg.det(A_i)/det_A
    
    return x.tolist()
    pass