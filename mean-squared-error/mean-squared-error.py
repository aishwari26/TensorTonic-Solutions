import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    x =np.asarray(y_pred, dtype=float)
    y=np.asarray(y_true,dtype=float)
    return float(np.mean((y-x)**2))
    pass