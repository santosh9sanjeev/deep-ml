import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    matrix = np.array(a)
    vec = np.array(b)
    
    mat_shape = np.shape(matrix)
    vec_shape = np.shape(vec)

    if vec_shape[0]!=mat_shape[1]:
        return -1

    out = np.matmul(matrix,vec)
    return out
