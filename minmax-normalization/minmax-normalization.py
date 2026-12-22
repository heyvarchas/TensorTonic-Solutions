import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X = np.array(X, dtype=float)
    if axis==1:
        for i in range(len(X)):
            m = min(X[i])
            M = max(X[i])
            if (M-m<=eps):
                for j in range(len(X[i])):
                    X[i][j]=0
                continue
            
            for j in range(len(X[i])):
                X[i][j] = (X[i][j]-m)/(M-m)

        return X

    else:
        return np.transpose(minmax_scale(np.transpose(X), 1, eps))