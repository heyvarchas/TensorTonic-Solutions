import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    return sum([abs(x[i]-y[i]) for i in range(len(x))])