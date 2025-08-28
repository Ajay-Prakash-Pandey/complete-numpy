import numpy as np

x=[1,2,3,4]

y=np.array(x)
print(y)
# n=int(input("Enter the size of array: "))
# z=np.array([int(input(f"Enter a value of {i+1}: ")) for i in range (n)])
# print(z)
# print(type(z))
# print(z.dtype)
# print(z.ndim)
# print(z.shape)

# Type the elements of the array:


print()
arr2=np.array([[1,2,3,4],[4,3,2,1],[2,3,1,4]])
print(arr2)
print(type(arr2))
print(arr2.dtype)
print(arr2.shape)


arr3=np.array([[[1,2,3,4],[4,3,2,1],[2,3,1,4]]])
print(arr3)
print(type(arr3))
print(arr3.dtype)
print(arr3.shape)

arr3=np.array([[[1,2,3,4],[4,3,2,1],[2,3,1,4]]],ndmin=5)
print(arr3)
print(type(arr3))
print(arr3.dtype)
print(arr3.shape)
