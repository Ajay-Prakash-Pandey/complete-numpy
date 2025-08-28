import numpy as np

data=np.array([1,2,3,4,5])
print("Original array:",data)
data=np.insert(data,2,99)
print("Array after insertion:",data)

data2d=np.array([[1,2,3],[4,5,6]])
data2d=np.insert(data2d,1,[78,99,100],axis=0)
print("2D Array after insertion:",data2d)

# delete 
deletedata=np.delete(data,2)
print("Array after deletion:",deletedata)

deletedata2d=np.delete(data2d,1,axis=0)
print("2D Array after deletion:",deletedata2d)