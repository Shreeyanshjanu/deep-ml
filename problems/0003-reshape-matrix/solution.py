
import numpy as np
def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    new_row = new_shape[0]
    new_col = new_shape[1]
    row = len(a)
    col = len(a[0])
    if new_col*new_row != col * row:
        return []
    A = np.array(a)
    reshaped_matrix = np.reshape(A,(new_row,new_col)).tolist()
    return reshaped_matrix