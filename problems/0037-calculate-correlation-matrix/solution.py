import numpy as np

def calculate_correlation_matrix(X, Y=None):
    # Your code here
    X = np.asarray(X, dtype=float)
    if Y is None:
        Y=X
    else:
        Y = np.asarray(Y, dtype=float)

    X_centered = X - np.mean(X, axis=0)
    Y_centered = Y - np.mean(Y, axis=0)

    X_std = np.std(X, axis=0)
    Y_std = np.std(Y, axis=0)

    n_samples = X.shape[0]
    cov_matrix =( X_centered.T @ Y_centered) / n_samples

    corr_matrix = cov_matrix / np.outer(X_std,Y_std)

    return corr_matrix
    pass