import numpy as np

# Searching in array
data = np.array([1,2,4,5,4,3,1,4,2,1,1,3,45,3,21,4])
print(np.where(data == 3))


# in sorted array where we can insert element
data1 = np.array([1, 2, 4, 6, 7, 8, 9])
print(np.searchsorted(data1, [3,5,7], side='left'))

# sorting in numpy
sorted_data = np.sort(data1)
print(sorted_data)

StringData=np.array(["banana","cherry",'mango','apple'])
sortString=np.sort(StringData)
print(sortString)

boolData=np.array([True,False,True,True,False])
sortbool=np.sort(boolData)
print(sortbool)

# int2d=np.array([[3,2,4],[5,0,1]]) # this is not possible because mno of element en noth row are not same

# if need to add all array sort so we need to join first both array the sort and then spilt 
int2d=np.array([[3,2,7,4],[5,4,8,3]])
sort2dint=np.sort(int2d)
print(sort2dint)

# filter function

intdata=np.array([41,42,43,44])
booldata=np.array([True,False,True,False])
TrIN=intdata[booldata]
print(TrIN)

 #now we will creatye filter array
 #that will return only values highdr than 42

data1=np.array([42,43,41,44,24,25,44,35,39,51,41])
emdata=[]
for ele in data1:
    if ele > 41:
        emdata.append(True)
    else:
        emdata.append(False)
fdata=data1[emdata]
print(emdata)
print(fdata)

# create a filter array that will return only even element from the original array

number=np.array([1,2,3,4,5,6,7,8,9])
evenNo=[]
oddNo=[]
for no in number:
    if no%2==0:
        evenNo.append(True)
        oddNo.append(False)
    else:
        evenNo.append(False)
        oddNo.append(True)
even=number[evenNo]
print(evenNo)
print(even)
odd=number[oddNo]
print(oddNo)
print(odd)

# yes, also create  array filter directly from array

 #that will return only values highdr than 42
data3=np.array([41,42,43,44,45])
empty=data3>42
greter42=data3[empty]
print(greter42)
