import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    A = np.array(a)
    B = np.array(b)
    r1 = len(a)
    c1 = len(a[0])
    r2 = len(b)
    c2 = len(b[0])
    if c1!=r2:
        return -1
    
    c = np.dot(A,B).tolist()

    return c