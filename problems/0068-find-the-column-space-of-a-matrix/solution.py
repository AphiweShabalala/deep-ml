
import numpy as np

def matrix_image(A):
    # Write your code here
    pass
    A = np.asarray(A, dtype=float)
    if A.size == 0.0:
        return np.empty((0,0))
    
    R = A.copy()
    num_rows,num_cols = R.shape
    pivot_row = 0
    pivot_cols = []

    for col in range(num_cols):
        if pivot_row>= num_rows:
            break
        
        max_row = pivot_row + np.argmax(np.abs(R[pivot_row:, col]))

        if np.abs(R[max_row,col])<1e-10:
            continue

        if max_row != pivot_row:
            R[[pivot_row,max_row]] = R[[max_row,pivot_row]]
        
        R[pivot_row] = R[pivot_row] / R[pivot_row, col]
        for r in range(num_rows):
            if r != pivot_row:
                 R[r] = R[r] - R[r, col] * R[pivot_row]
        
        pivot_cols.append(col)
        pivot_row += 1
    return A[:, pivot_cols]

