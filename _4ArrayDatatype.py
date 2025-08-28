import numpy as np

data1 = np.array([1, 2, 3,'a','v','c'],dtype=object)
print(data1.dtype) 
print(data1)
data2 = np.array([1, 2, 3, 4, 5, 6])

Convert_data = data2.astype(str)
print(Convert_data.dtype)
print(Convert_data)
Convert_dataa = Convert_data.astype(int)
print(Convert_dataa)