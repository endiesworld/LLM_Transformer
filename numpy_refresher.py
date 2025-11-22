import numpy as np


def numpy_refresher():
    
    # 1D array (vector)
    """
    In NumPy terms: this is a 1D array with shape (2,).

    In math / linear algebra language: we treat this as a vector, not a matrix.
    """
    a = np.array([2, 5])

    # 2D array (matrix)
    """ 
    In NumPy terms: this is a 2D array with shape (2, 3).
    In math / linear algebra language: we treat this as a matrix.
    """
    b = np.array([[1, 2, 3], [4, 5, 6]])

    # A matrix must be 2-dimensional in NumPy, for example:
    np.array([[2, 5]])      # shape (1, 2) → 1 row, 2 columns (a 1×2 matrix)
    np.array([[2], [5]])    # shape (2, 1) → 2 rows, 1 column (a 2×1 matrix)
    # Note: np.array([2, 5]) has shape (2,) and is not a matrix.

    a = np.array([2, 5])
    b = np.array([[2, 5]])
    c = np.array([[2], [5]])

    print(a.shape)  # (2,)
    print(b.shape)  # (1, 2)
    print(c.shape)  # (2, 1)
    print(a.ndim)   # 1
    print(b.ndim)   # 2
    print(c.ndim)   # 2

    # Column / Row vector

    """
    So when you see: np.array([2, 5])
    your brain goes: “horizontal → row vector”. Totally natural.
    But in NumPy, the only thing that matters is the shape:

    It is a 1D array (vector) with shape (2,). It is neither a row vector nor a column vector in strict matrix terms.

    How to make it explicitly row or column vector:
    If you need a row vector (1 × 2 matrix):

    v = np.array([2, 5])       # shape (2,)
    v_row = v.reshape(1, 2)    # shape (1, 2)
    # or:
    # v_row = v[np.newaxis, :]  # same shape (1, 2)

    If you need a column vector (2 × 1 matrix):
    v_col = v.reshape(2, 1)    # shape (2, 1)
    # or:
    # v_col = v[:, np.newaxis]  # same shape (2, 1)
    """


    # Mathematical dimension (from linear algebra)
    """

    1. Mathematically: what dimension is [2, 5]?

    In math, a vector like [2
                            5]

    It has 2 components
    It lives in a 2-dimensional space (the plane: x–y plane)
    So mathematically:

    [2, 5] is a 2-dimensional vector (2D),
    because it has 2 coordinates: one along the x-axis, one along the y-axis.
    """

    # Array/tensor dimension (from NumPy / PyTorch)
    """
    In NumPy: what dimension is np.array([2, 5])?

    NumPy uses “dimension” in a different way:

    It cares about how many axes the array has.

    a = np.array([2, 5])
    print(a.shape)   # (2,)

    Shape (2,) means:

    1 axis (so NumPy calls it a 1D array)

    length 2 along that axis
        
    """

    x = np.array([[1,2],[3,4]])
    y = np.array([[5,6],[7,8]])

    v = np.array([9,10])
    w = np.array([11, 12])

    # Inner product of vectors; both produce 219
    print(v.dot(w))
    print(np.dot(v, w))

    # Matrix / vector product; both produce the rank 1 array [29 67]
    print(x.dot(v))
    print(np.dot(x, v))

    # Matrix / matrix product; both produce the rank 2 array
    # [[19 22]
    #  [43 50]]
    print(x.dot(y))
    print(np.dot(x, y))


    x = np.array([[1,2],[3,4]])

    print(np.sum(x))  # Compute sum of all elements; prints "10"
    print(np.sum(x, axis=0))  # Compute sum of each column; prints "[4 6]"
    print(np.sum(x, axis=1))  # Compute sum of each row; prints "[3 7]"


if __name__ == "__main__":
    a = np.array([[1,2], [3, 4]])
    b = np.array([[2,1], [3, 2]])
    
    print( a @ b )  # Matrix multiplication
    print( a * b )  # Element-wise multiplication   
    print( np.dot(a, b) )  # Another way to do matrix multiplication

