import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    if np.linalg.norm(a)==0 or np.linalg.norm(b)==0:
        return 0.0
    else:
        v= np.dot(a,b)
        r=np.linalg.norm(a)
        c=np.linalg.norm(b)
        return float(v/(r*c))
    