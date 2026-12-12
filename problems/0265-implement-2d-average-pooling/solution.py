def avg_pool_2d(input_matrix: list[list[float]], pool_size: int) -> list[list[float]]:
    """
    Perform 2D average pooling on the input matrix.
    
    Args:
        input_matrix: 2D input array of shape (H, W)
        pool_size: Size of the square pooling window
        
    Returns:
        2D array after average pooling of shape (H//pool_size, W//pool_size)
    """
    # Your code here
    height = len(input_matrix)
    width = len(input_matrix[0])
    out_h = height // pool_size
    out_w = width // pool_size
    window_area = pool_size * pool_size

    output = []
    for i in range(out_h):
        row = []
        r_start = i * pool_size
        for j in range(out_w):
            c_start = j * pool_size
            window_sum = sum(
                input_matrix[r][c]
                for r in range(r_start, r_start + pool_size)
                for c in range(c_start, c_start + pool_size)
            )
            row.append(window_sum / window_area)
        output.append(row)

    return output
    pass