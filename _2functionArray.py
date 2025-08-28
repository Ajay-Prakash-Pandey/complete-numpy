import numpy as np

# Array filled with 0
arr = np.zeros((3, 4))
print(arr)

# Array filled with 1
arr = np.ones((3, 4))
print(arr)

# Array filled with a specific value
arr = np.full((3, 4), 7)
print(arr)


# creating Array with range function
arr = np.empty((3, 4))
print(arr)

# creating Array with range function
rangeArray=np.arange(1,10,2)
print(rangeArray)

# creating Array with digonal element is 1

DiagonalArray=np.eye(3,4)
print(DiagonalArray)

# creating Array with line space

ArrayLineSpace=np.linspace(1,10,5)
print(ArrayLineSpace)