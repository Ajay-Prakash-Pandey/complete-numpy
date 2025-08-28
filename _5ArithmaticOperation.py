import numpy as np

# Addition of array
print("Addition  of array")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
arradd=arr1+3
arraddfunction=np.add(arr1, 3)
arraddfunction2=np.add(arr1, arr2)
addArr2=arr1+arr2

print("Addition with scalar:", arradd)
print(f"Addition with {arr1}+{arr2} array is:", addArr2)
print("Addition with function:", arraddfunction)
print(f"Addition with function {arr1}+{arr2} array is:", arraddfunction2)
print()

# Subtraction of array
print("Subtraction of array")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
arrsub=arr1-3
addArr2=arr1-arr2
arrsubfunction=np.subtract(arr1, 3)
arrsubfunction2=np.subtract(arr1, arr2)
print("Subtraction with scalar:", arrsub)
print(f"Subtraction with {arr1}-{arr2} array is:", addArr2)
print("Subtraction with function:", arrsubfunction)
print(f"Subtraction with function {arr1}-{arr2} array is:", arrsubfunction2)
print()

# Multiplication of array
print("Multiplication of array")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
arrmul=arr1*3
mulArr2=arr1*arr2
arrmulfunction=np.multiply(arr1, 3)
arrmulfunction2=np.multiply(arr1, arr2)
print("Multiplication with scalar:", arrmul)
print(f"Multiplication with {arr1}*{arr2} array is:", mulArr2)
print("Multiplication with function:", arrmulfunction)
print(f"Multiplication with function {arr1}*{arr2} array is:", arrmulfunction2)
print()

# Division of array
print("Division of array")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
arrdiv=arr1/3
divArr2=arr1/arr2
arrdivfunction=np.divide(arr1, 3)
arrdivfunction2=np.divide(arr1, arr2)
print("Division with scalar:", arrdiv)
print(f"Division with {arr1}/{arr2} array is:", divArr2)
print("Division with function:", arrdivfunction)
print(f"Division with function {arr1}/{arr2} array is:", arrdivfunction2)
print()

# modulo of array
print("Modulo of array")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
arrmod=arr1%3
modArr2=arr1%arr2
arrmodfunction=np.mod(arr1, 3)
arrmodfunction2=np.mod(arr1, arr2)
print("Modulo with scalar:", arrmod)
print(f"Modulo with {arr1}%{arr2} array is:", modArr2)
print("Modulo with function:", arrmodfunction)
print(f"Modulo with function {arr1}%{arr2} array is:", arrmodfunction2)

# power of Array
power=arr1**3
powerArr2=arr1**arr2
arrpowerfunction=np.power(arr1, 3)
arrpowerfunction2=np.power(arr1, arr2)
print("Power with scalar:", power)
print(f"Power with {arr1}**{arr2} array is:", powerArr2)
print("Power with function:", arrpowerfunction)
print(f"Power with function {arr1}**{arr2} array is:", arrpowerfunction2)

# reciprocal of array
reciprocal1 = 1 / arr1
reciprocal2 = 1 / arr2
arrreciprocalfunction1 = np.reciprocal(arr1)
arrreciprocalfunction2 = np.reciprocal(arr2)
print("Reciprocal with scalar:", reciprocal1)
print(f"Reciprocal with {arr1} array is:", arrreciprocalfunction1)
print("Reciprocal with function:", arrreciprocalfunction1)
print(f"Reciprocal with function {arr1} array is:", arrreciprocalfunction1)


# 2-d array operations

print("Addition in 2-d array")
arr2d1 = np.array([[1, 2, 3], [4, 5, 6]])
arr2d2 = np.array([[7, 8, 9], [10, 11, 12]])
arr2dadd=arr2d1+3
arraddfunction=np.add(arr2d1, 3)
arraddfunction2=np.add(arr2d1, arr2d2)
addArr2=arr2d1+arr2d2

print("Addition with scalar:", arr2dadd)
print(f"Addition with {arr2d1}+{arr2d2} array is:", addArr2)
print("Addition with function:", arraddfunction)
print(f"Addition with function {arr2d1}+{arr2d2} array is:", arraddfunction2)
print()

# Subtraction in 2-d array
print("Subtraction in 2-d array")
arr2dsub=arr2d1-3
arrsubfunction=np.subtract(arr2d1, 3)
arrsubfunction2=np.subtract(arr2d1, arr2d2)
subArr2=arr2d1-arr2d2
print("Subtraction with scalar:", arr2dsub)
print(f"Subtraction with {arr2d1}-{arr2d2} array is:", subArr2)
print("Subtraction with function:", arrsubfunction)
print(f"Subtraction with function {arr2d1}-{arr2d2} array is:", arrsubfunction2)
print()

# multiplication in 2-d array
print("Multiplication in 2-d array")
arr2dmul=arr2d1*3
arrmulfunction=np.multiply(arr2d1, 3)
arrmulfunction2=np.multiply(arr2d1, arr2d2)
mulArr2=arr2d1*arr2d2
print("Multiplication with scalar:", arr2dmul)
print(f"Multiplication with {arr2d1}*{arr2d2} array is:", mulArr2)
print("Multiplication with function:", arrmulfunction)
print(f"Multiplication with function {arr2d1}*{arr2d2} array is:", arrmulfunction2)
print()

# division in 2-d array
print("Division in 2-d array")
arr2ddiv=arr2d1/3
divArr2=arr2d1/arr2d2
arrdivfunction=np.divide(arr2d1, 3)
arrdivfunction2=np.divide(arr2d1, arr2d2)
print("Division with scalar:", arr2ddiv)
print(f"Division with {arr2d1}/{arr2d2} array is:", divArr2)
print("Division with function:", arrdivfunction)
print(f"Division with function {arr2d1}/{arr2d2} array is:", arrdivfunction2)
print()

# modulo in 2-d array
print("Modulo in 2-d array")
arr2dmod=arr2d1%3
modArr2=arr2d1%arr2d2
arrmodfunction=np.mod(arr2d1, 3)
arrmodfunction2=np.mod(arr2d1, arr2d2)
print("Modulo with scalar:", arr2dmod)
print(f"Modulo with {arr2d1}%{arr2d2} array is:", modArr2)
print("Modulo with function:", arrmodfunction)
print(f"Modulo with function {arr2d1}%{arr2d2} array is:", arrmodfunction2)
print()

# power  iin 2-d array
print("Power in 2-d array")
arr2dpower=arr2d1**3
powerArr2=arr2d1**arr2d2
arrpowerfunction=np.power(arr2d1, 3)
arrpowerfunction2=np.power(arr2d1, arr2d2)
print("Power with scalar:", arr2dpower)
print(f"Power with {arr2d1}**{arr2d2} array is:", powerArr2)
print("Power with function:", arrpowerfunction)
print(f"Power with function {arr2d1}**{arr2d2} array is:", arrpowerfunction2)
print()

# reciprocal  iin 2-d array
print("reciprocal in 2-d array")
arr2dreciprocal=1/arr2d1
reciprocal2 = 1 /arr2d2
arrreciprocalfunction1 = np.reciprocal(arr2d1)
arrreciprocalfunction2 = np.reciprocal(arr2d2)
print("Reciprocal with scalar:", reciprocal1)
print(f"Reciprocal with {arr2d1} array is:", arrreciprocalfunction1)
print("Reciprocal with function:", arrreciprocalfunction1)
print(f"Reciprocal with function {arr2d1} array is:", arrreciprocalfunction1)

