import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    X=np.asarray(X,dtype=float)
    maxi=np.max(X,axis=axis,keepdims=True)
    mini=np.min(X,axis=axis,keepdims=True)
    rangee=maxi-mini
    condition=rangee>eps

    # Avoid division by zero
    safe_range=np.where(condition,rangee,1.0)
    
    # Apply Min-Max normalization
    normalize= (X-mini)/safe_range

     # Set slices with small ranges to zero
    result = np.where(condition, normalize, 0.0)

    return result