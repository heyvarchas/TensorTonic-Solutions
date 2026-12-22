import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    # Write code here
    
    if type(x[0])!=list:
        x = np.array(x)
        return np.exp(x-max(x))/sum(np.exp(x-max(x)))

    else:
        l=[]
        for i in x:
            l.append(softmax(i))
        return np.array(l)
    