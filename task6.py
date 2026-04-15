import numpy as np

def weighted_accuracy(y_true, y_pred):
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    
    # Assign weights: class 0 → 1, class 1 → 2
    weights = np.where(y_true == 1, 2, 1)
    
    # Correct predictions (True/False → 1/0)
    correct = (y_true == y_pred).astype(int)
    
    # Weighted accuracy
    return np.sum(weights * correct) / np.sum(weights)