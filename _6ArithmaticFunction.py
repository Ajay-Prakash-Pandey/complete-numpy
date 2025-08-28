import numpy as np
# in 1-d Array
print("in 1-d Array")
data1=np.array([[1,2,3],[4,0,6]])
print("Minimum of data1:", np.min(data1),np.argmin(data1))
print("Maximum of data1:", np.max(data1),np.argmax(data1))
print("Square root of data1:", np.sqrt(data1))

angle=np.array([0,30,45,60,90])
print("Sine of angles:", np.sin(angle))
print("Cosine of angles:", np.cos(angle))
print("Tangent of angles:", np.tan(angle))
print("Cot of angles:", 1/np.tan(angle))
print("Sec of angles:", 1/np.cos(angle))
print("Cosec of angles:", 1/np.sin(angle))
print("Sine of angles:", np.sin(np.radians(angle)))
print("Cosine of angles:", np.cos(np.radians(angle)))
print("Tangent of angles:", np.tan(np.radians(angle)))
print("Cot of angles:", 1/np.tan(np.radians(angle)))
print("Sec of angles:", 1/np.cos(np.radians(angle)))
print("Cosec of angles:", 1/np.sin(np.radians(angle)))
print("Cumulative sum of angles:", np.cumsum(angle))
# in 2-d Array
print("in 2-d Array")
data2=np.array([[1,2,3],[4,0,6]])
print("Minimum of data2:", np.min(data2,axis=0),np.argmin(data2,axis=0))
print("Maximum of data2:", np.max(data2,axis=1),np.argmax(data2,axis=1))
print("Square root of data2:", np.sqrt(data2))


