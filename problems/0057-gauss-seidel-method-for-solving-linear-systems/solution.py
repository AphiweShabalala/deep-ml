import numpy as np

def gauss_seidel(A, b, n, x_ini=None):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)

    if x_ini is None:
        x = np.zeros_like(b, dtype=float)
    else:
        x = np.asarray(x_ini,dtype=float).copy()

    num_rows = len(b)

    for _ in range(n):
        for i in range(num_rows):
            other_terms = np.dot(A[i,:i],x[:i]) + np.dot(A[i,i+1:], x[i + 1:])
            x[i] = (b[i] - other_terms)/A[i,i]
    return x
    
