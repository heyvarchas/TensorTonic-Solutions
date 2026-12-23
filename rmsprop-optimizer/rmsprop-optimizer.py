import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    """
    Returns (new_w, new_s) with the same shapes as the inputs.
    """
    # Write code here

    if type(w[0])==list:
        x = [rmsprop_step(w[i], g[i], s[i], lr, beta, eps) for i in range(len(w))]
        return ([y[0] for y in x], [y[1] for y in x])
        
    s = [round(beta*s[i] + (1-beta)*g[i]*g[i], 6) for i in range(len(s))]

    w = [round(w[i] - lr*g[i]/(np.sqrt(s[i]+eps)), 6) for i in range(len(w))]

    return (w, s)
    