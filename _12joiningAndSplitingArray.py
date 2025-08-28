
import numpy as np

# joining in array
data1=np.array([1,2,3,4,5])
data2=np.array([6,7,8,9,10])
data1_plus_2=np.concatenate((data1,data2))
print(f'join of {data1} and {data2} is {data1_plus_2}')

data2d1=np.array([[6,7,8],[9,10,11]])
data2d2=np.array([[12,13,14],[15,16,17]])
data2d1_plus_2=np.concatenate((data2d1,data2d2),axis=0)
print(f'join of \n{data2d1} and \n{data2d2} is \n{data2d1_plus_2}')

# using Stack()
stackjoin=np.stack((data1,data2),axis=1)
print(f'stack of \n{data1} and \n{data2} is \n{stackjoin}')
# joining array using stack function along row
d1=np.array([[1,2,3],[4,5,6]])
d2=np.array([[6,5,4],[3,2,1]])
output4=np.hstack((d1,d2))
print("joining array using stack function along row",output4)
# joining array using stack function along col
output5=np.vstack((d1,d2))
print("joining array using stack function along col",output5)

# joining array using stack function along height
output6=np.dstack((d1,d2))
print("joining array using stack function along height",output6)


# spliting in array

dataa1=np.array([1,2,3,4,5,6,7,8,9])
print(dataa1)
sdataa=np.split(dataa1,[3,6])
print(sdataa)
print(sdataa[0])

dataa2d=np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])
print(np.split(dataa2d,2))
sdataa2d=np.split(dataa2d,2,axis=1)
print(sdataa2d)