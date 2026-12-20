import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]
