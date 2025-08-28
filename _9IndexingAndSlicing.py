import numpy as np

# indexing
data = np.array([1, 2, 3, 4, 5])
print("Original array:", data)
print("Element at index 0:", data[0])
print("Elements from index 1 to 3:", data[1:4])
print("Last element:", data[-4:-1])

# 2-d array
data_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("Original 2D array:\n", data_2d)
print("Element at (0, 1):", data_2d[0, 1])
print("Elements from row 1:", data_2d[1, :])

#Array indexing is same as accessing array element

# 1 d array 
import numpy as np
array1=np.array([1,2,3,4])

print(array1[0])

# we can get two element for adding them
print(array1[2]+array1[3])

for ele in array1:
    print(ele)

# 2 d array 

array2d=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print("Second element in the 1st row",array2d[0][1])

# for row in array2d:
#     for col in array2d:
#         print(array2d[row][col])


array3d=np.array([[[1,2,3],[4,5,6],[7,8,9]],[[9,8,7],[6,5,4],[3,2,1]],[[1,2,3],[4,5,6],[7,8,9]],[[9,8,7],[6,5,4],[3,2,1]]])
print(array3d[1][0][0])

# Slicing array-> means taking element from one given position to another given position

import numpy as np
slice1=np.array([1,2,3,4,5,6,7,8,9])
print(slice1[3:7])
# from point to end
print(slice1[3:])
# from end to point
print(slice1[:7])
# negative indexing
print(slice1[:-1])

# slicing with condtion
print(slice1[0:8:2])


# slicing in 2D array

slice2=np.array([[1,2,3,4,5,6,7,8,9],[9,8,7,6,5,4,3,2,1]])
print(slice2[0,1:4],slice2[1,0:])
