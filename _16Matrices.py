import numpy as np

data1 = np.matrix([[1, 2], [4, 5]])
data2 = np.matrix([[7, 8], [10, 11]])
print(data1)
print(type(data1))
print(data1*data2)
print(data1.dot(data2))  # Matrix multiplication


data1 = np.array([[1, 2], [4, 5]])
print(data1)
print(type(data1))
print(data1*data2)
print(data1.dot(data2))  # Matrix multiplication


# transpose of matrix
print("transpose of matrix")
dat = np.matrix([[1, 2, 3], [4, 5, 6]])
print(dat)
print(np.transpose(dat))

# swapaxes
print(np.swapaxes(dat, 0, 1))

sqmatrix = np.matrix([[1, 2], [3, 4]])
print(sqmatrix)
inversematrix = np.linalg.inv(sqmatrix)
print(inversematrix)

# powermatrix
print("power of matrix")
print(np.linalg.matrix_power(sqmatrix, 2))
# determinant 
determinant = np.linalg.det(sqmatrix)
print(determinant)