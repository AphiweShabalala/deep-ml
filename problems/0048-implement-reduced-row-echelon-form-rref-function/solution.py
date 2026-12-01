import numpy as np

def rref(matrix):
    # Your code here
    A = np.asarray(matrix, dtype=float).copy()
    num_rows, num_cols = A.shape
    pivot_row = 0

    for col in range(num_cols):
        if pivot_row >= num_rows:
            break
        
        max_row = pivot_row + np.argmax(np.abs(A[pivot_row:,col]))
        if np.abs(A[max_row,col])< 1e-10:
            continue
        if max_row != pivot_row:
            A[[pivot_row,max_row]] = A[[max_row,pivot_row]]

        A[pivot_row] = A[pivot_row]/A[pivot_row,col]

        for r in range(num_rows):
            if r != pivot_row:
                A[r] = A[r] - A[r,col]*A[pivot_row]
        pivot_row += 1
    A[np.abs(A)< 1e-10] = 0.0
    return A

    pass
