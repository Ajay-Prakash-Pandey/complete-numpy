import numpy as np

data1=np.array([[1,2,3],[4,5,6]])
np.random.shuffle(data1)
print(data1)

data2=np.array([1,2,3,4,6,3,65,4,6,36,326,2356,76,867,4])
uniquedata=np.unique(data2,return_index=True,return_counts=True)
print(uniquedata)

data3=np.array([1,2,3,4,5,6,7,8,9])
resize=np.resize(data3,(3,3))
print(resize)

# flatten or ravel
flatten=resize.flatten()
print(flatten)

ravel = np.ravel(resize)
print(ravel)