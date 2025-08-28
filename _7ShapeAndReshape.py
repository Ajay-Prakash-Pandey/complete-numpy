import numpy as np

data1 = np.array([[1, 2, 3, 4, 5, 6], [4, 5, 6, 7, 8, 9]])
print("Original array:", data1)
print("Shape of original array:", data1.shape)


data2 = np.array([1, 2, 3, 4, 5, 6], ndmin=5)
print("Original array:", data2)
print("Number of dimensions:", data2.ndim)
print("Shape of original array:", data2.shape)


reshaped_data1=data1.reshape(3,4)
print("Reshaped array:", reshaped_data1)
print("Shape of reshaped array:", reshaped_data1.shape)

reshaped_data2=data2.reshape(2,3)
print("Reshaped array:", reshaped_data2)
print("Shape of reshaped array:", reshaped_data2.shape)

# reshaping to 1-d
reshaped_data3=data1.reshape(-1)
print("Reshaped array:", reshaped_data3)
print("Shape of reshaped array:", reshaped_data3.shape)