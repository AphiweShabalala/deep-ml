import numpy as np

def shuffle_data(X, y, seed=None):
    # Your code here
    X = np.asarray(X, dtype=float)
    y = np.asarray(y,dtype=float)
    
    if seed is not None:
        np.random.seed(seed)

    idx = np.random.permutation(X.shape[0])
    return (X[idx],y[idx])
    
    
    pass