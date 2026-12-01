import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.asarray(matrix)
    if mode == 'row':
        means = np.mean(matrix, axis = 1)
    elif mode == 'column':
        means = np.mean(matrix, axis=0)
    else:
        raise ValueError("Mode must be 'row' or 'column'")
    return means.tolist()