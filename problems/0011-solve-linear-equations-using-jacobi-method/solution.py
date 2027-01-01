import numpy as np

def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    size = len(b)
    x = np.zeros(size)
    for _ in range(n):
        new_x = np.zeros(size)
        for i in range(size):
            total = 0
            for j in range(size):
                if i!=j:
                    total += A[i][j] * x[j]
            new_x[i] = (b[i]-total)/A[i][i]
        x = new_x
    return np.round(x,4).tolist()



