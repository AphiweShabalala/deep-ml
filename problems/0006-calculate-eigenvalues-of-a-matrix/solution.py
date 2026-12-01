import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    array = np.asarray(matrix)
    eigenvalues = np.linalg.eigvals(array)
    return eigenvalues.tolist()