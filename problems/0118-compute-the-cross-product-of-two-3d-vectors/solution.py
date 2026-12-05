import numpy as np

def cross_product(a, b):
    # Your code here
    a = np.asarray(a,dtype=float)
    b = np.asarray(b, dtype=float)

    return np.cross(a,b)
    pass