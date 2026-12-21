import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    x = list(set(y))
    p = [0 for _ in range(len(x))]
    for i in range(len(x)):
        p[i] = sum([1 if y[j] == x[i] else 0 for j in range(len(y))])/len(y)

    return -sum([m*np.log(m)/np.log(2) if m!=0 else 0 for m in p])