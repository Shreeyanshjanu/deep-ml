import numpy as np

def linear_regression_normal_equation(X, y):

    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)

    X_T = np.transpose(X)
    X_T_X  = X_T @ X 
    X_T_Y = X_T @ y 
    X_T_V_I = np.linalg.inv(X_T_X)
    
    theta = X_T_V_I @ X_T_Y
    return np.round(theta, 4).tolist()