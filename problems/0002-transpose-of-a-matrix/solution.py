def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    # if not a or not a[0]:   return []
    # rows, cols = len(a), len(a[0])
    # return [
    #     [a[r][c] for r in range(rows)]
    #     for c in range(cols)
    # ]
    return [list(col) for col in zip(*a)]

