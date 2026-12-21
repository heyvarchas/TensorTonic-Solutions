import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    # Write code here
    L = []

    for i in range(len(y_true)):
        y_pred[i] = min(1-eps, max(eps, y_pred[i]))
        L.append(-(y_true[i]*math.log(y_pred[i]) + (1-y_true[i])*math.log(1-y_pred[i])))

    return L