import numpy as np

def linear_regression_normal_equation(X, y):

    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)

    m, n = X.shape

    theta = np.zeros(n)

    alpha = 0.02
    tolerance = 1e-10
    max_iterations = 2000000

    for i in range(max_iterations):

        y_pred = X @ theta

        error = y_pred - y

        gradients = (X.T @ error) / m

        theta = theta - alpha * gradients

        if np.linalg.norm(gradients) < tolerance:
            break

    return [round(float(i), 4) for i in theta]