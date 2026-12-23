# Numpy - Numerical Python
'''Library to perform mathematical operations, matrix operation'''
'''It provides a powerful data structure called an ndarray (N-dimensional array) to store and manipulate data.'''

'''function(block of code)
module(file) which can consists of functions
package(folder) which can consists of functions and modules
library () which can consists of functions, modules and package'''

# Importing NumPy:
'''import numpy as np'''

# NumPy Array (ndarray)
'''An ndarray is an N-dimensional array provided by NumPy. It is used to store multiple elements of the same data type.'''

# Types of NumPy Arrays:-

# One-Dimensional Array (1D)
'''An array containing elements in a single row.'''

'''import numpy as np
n = np.array([1, 2, 3])
print(n)
print(type(n))'''

# Two-Dimensional Array (2D)
'''An array containing rows and columns (matrix format).'''

'''import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)
print(type(arr))'''

# Three-Dimensional Array (3D)
'''An array containing multiple 2D arrays.'''

'''import numpy as np
arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(arr)
print(type(arr))'''

# Array operations
'''import numpy as np
arr1 = np.array([10, 20, 30])
arr2 = np.array([1, 2, 3])
print(arr1 + arr2)'''

# Array Creation Functions
'''print(np.zeros(5))
print(np.ones(3))
print(np.size(arr1))
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.size(arr))'''

# built-in functions
'''print(sum(arr1))
print(min(arr1))
print(max(arr1))
print(np.mean(arr1))
print(np.median(arr1))'''

'''import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.size(arr))
print(np.ndim(arr))
print(np.shape(arr))'''

# Mathematical Operations
'''import numpy as np
arr = np.array([10, 20, 30, 40, 50])
print(arr + 5)
print(arr - 5)
print(arr * 5)
print(arr.dtype)'''

# Slicing and indexing
'''import numpy as np
arr = np.array([10, 20, 30, 40, 50])
print(arr[0])
print(arr[1:4])
print(arr[::-1])
print(arr[-4:-1])
print(arr[-4:])
print(arr[-1:-6:-1])'''

# arange
'''import numpy as np
arr1 = np.arange(1, 10)
print(arr1)
print()
arr2 = arr1.reshape(3, 3)
print(np.ndim(arr2))
print(arr2)'''

# Student marks
# Weather analysis

# Create a 3x3 matrix and find the sum of each row
'''[1, 2, 3 
 4, 5, 6
 7, 8, 9]'''   # 6, 15, 24
'''import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(np.sum(arr, axis = 1))   # row-wise operation
# print(np.sum(arr, axis = 0))   # column-wise operation'''

# Find maximum and minimum without using max() and min()
'''import numpy as np
values = 30, -2, 56, 0, -4, 98
arr = np.array(values)
maxi = arr[0]
mini = arr[0]
for i in range(len(arr)):
    if arr[i] > maxi:
        maxi = arr[i]
    if arr[i] < mini:
        mini = arr[i]
print(maxi)
print(mini)'''

# Replace all negative numbers with zero
'''import numpy as np
arr = np.array([13, -4, 56, -32, 16, 20, -3, -12, 63])
for i in range(len(arr)):
    if arr[i] < 0:
        arr[i] = 0
print(arr)'''

# Convert one dimensional array into two dimensional array
'''import numpy as np
arr1 = np.arange(1, 5)
arr2 = arr1.reshape(2, 2)
print(arr2)'''

# Find all marks greater than 50
'''import numpy as np
values = 35, 60, 45, 85, 90, 25, 55
l = []
arr = np.array(values)
for i in range(len(arr)):
    if arr[i] > 50:
        l.append(int(arr[i]))
print(l)'''
            # or
'''import numpy as np
values = 35, 60, 45, 85, 90, 25, 55
arr = np.array(values)
result = arr[arr > 50]
print(result)'''