import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    # Convert to 3x3 array
    matrix = np.array(list).reshape(3, 3)

    # Helper to get stats for Axis 0, Axis 1, and Flattened
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(), 
            matrix.mean(axis=1).tolist(), 
            matrix.mean().tolist()
        ],
        'variance': [
            matrix.var(axis=0).tolist(), 
            matrix.var(axis=1).tolist(), 
            matrix.var().tolist()
        ],
        # ... repeat for standard deviation, max, min, and sum ...
    }

    return calculations