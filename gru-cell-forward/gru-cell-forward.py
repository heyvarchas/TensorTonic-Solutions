import numpy as np

def sigmoid(x):
    x = np.asarray(x)
    return 1/(1+np.exp(-x))

def gru_cell_forward(x: list, h_prev: list, params: dict) -> np.ndarray:
    """
    Returns the updated hidden state as a NumPy array matching the shape of h_prev.
    """
    # Write code here
    zt = sigmoid(np.matmul(x, params['Wz']) + np.matmul(h_prev, params['Uz']) + params['bz'])
    rt = sigmoid(np.matmul(x, params['Wr']) + np.matmul(h_prev, params['Ur']) + params['br'])
    cand = np.tanh(np.matmul(x, params['Wh']) + np.matmul(rt*h_prev, params['Uh']) + params['bh'])

    return (1-zt)*h_prev + zt*cand