import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid that handles lists or arrays.
    """
    x = np.array(x) # Converts list to array automatically
    return 1 / (1 + np.exp(-x))
        