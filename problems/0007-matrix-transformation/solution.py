import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    a = np.array(A)
    t = np.array(T)
    s = np.array(S)
    det_t = np.linalg.det(t)
    det_s = np.linalg.det(s)

    if int(det_s) == 0 or int(det_t) == 0:
        return -1
    inv_t = np.linalg.inv(t)
    
    a_s = np.dot(a,s)
    transformed_matrix = np.dot(inv_t,a_s).tolist()

    return transformed_matrix