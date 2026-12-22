import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    return np.sqrt(sum([(x[i]-y[i])**2 for i in range(len(x))]))