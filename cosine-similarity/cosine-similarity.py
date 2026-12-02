import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    r=np.linalg.norm(a)
    c=np.linalg.norm(b)
    if r==0 or c==0:
        return 0.0
    else:
        v= np.dot(a,b)
        return float(v/(r*c))
    