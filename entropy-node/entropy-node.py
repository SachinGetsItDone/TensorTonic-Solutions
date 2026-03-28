import numpy as np

def entropy_node(y):
    """
    Compute entropy for a single node using stable logarithms.
    """
    # Write code here
    y = np.array(y)

    n = len(y)

    if(n <= 1):
        return 0.0

    _, counts = np.unique(y, return_counts = True)

    probs = counts/n

    return float(-np.sum(probs * np.log2(probs)))
    