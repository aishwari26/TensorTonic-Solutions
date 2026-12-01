import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    if np.isscalar(x):
        v= np.exp(-x)
        return float(1/(1+v))
    else:
        x = np.asarray(x,dtype=float)
        v= np.exp(-x)
        return (1/(1+v))
    