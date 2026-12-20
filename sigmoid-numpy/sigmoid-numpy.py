import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    if type(x) != list:
        return 1/(1+np.exp(-x))
    else:
        return np.array([sigmoid(y) for y in x])