def compressed_col_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

    :param dense_matrix: List of lists representing the dense matrix
    :return: Tuple of (values, row indices, column pointer)
    """
    values = []
    row_indices = []
    col_pounter = [0]

    num_rows = len(dense_matrix)
    num_cols = len(dense_matrix[0])

    for col_idx in range(num_cols):
        for row_idx in range(num_rows):
            val = dense_matrix[row_idx][col_idx]
            if val !=0:
                values.append(val)
                row_indices.append(row_idx)
        col_pounter.append(len(values))
    return values,row_indices,col_pounter
    pass
