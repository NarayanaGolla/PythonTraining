import numpy as np
from numpy.random import randint
my_list = [1, 2, 3]
arr = np.array(my_list)
print("Array %s " %arr)

"""
Array [1 2 3] 
"""

my_mat = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("Array {}" .format(my_mat))

"""
Array [[1 2 3]
 [4 5 6]
 [7 8 9]]

"""

arr = np.arange(0,9) #[0 1 2 3 4 5 6 7 8]
arr = np.arange(0,9,2) # [0 2 4 6 8]


arr = np.zeros(3)
print(arr)
"""
[0. 0. 0.]
"""
arr = np.zeros((3,3))
print(arr)
"""
[[0. 0. 0.]
 [0. 0. 0.]
 [0. 0. 0.]]

"""
arr = np.zeros((2,3))
print(arr)
"""
[[0. 0. 0.]
 [0. 0. 0.]]

"""

arr = np.ones(1)
print(arr)
"""
[1.]

"""
arr = np.ones((1,2))
print(arr)
"""
[[1. 1.]]
"""

arr = np.linspace(0,5,5)
print(arr)

"""
[0.   1.25 2.5  3.75 5.  ]
"""

arr = np.eye(3)
print(arr)

"""
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]

"""
#Generates random numbers from a uniform distribution between 0 (inclusive) and 1 (exclusive).
arr = np.random.rand(5)
"""
[0.57246431 0.59479599 0.25928415 0.47537292 0.28842723]
"""

arr = np.random.rand(5,5)
"""
[[0.91292754 0.04055566 0.74119004 0.17475436 0.76643342]
 [0.77162065 0.74807704 0.41495804 0.63762822 0.78261445]
 [0.45169525 0.53924751 0.70921916 0.54001042 0.16967975]
 [0.30511274 0.61774443 0.33550609 0.38762768 0.20115652]
 [0.44728975 0.89695841 0.34373085 0.72718274 0.80619103]]
"""

a = np.random.rand(2, 3)

"""
[[0.12 0.45 0.78]
 [0.34 0.89 0.21]]
"""

#Generates random numbers from a standard normal distribution (Gaussian distribution).
arr = np.random.randn(5)
"""
[ 0.44319795 -1.01878875  0.79496924  0.5884607   0.81241784]
"""

arr = np.random.randn(5,5)
"""
[[ 0.86063899 -0.43054445 -0.97655421  0.75788299 -1.25166585]
 [ 1.09423317 -0.34180869  0.30258286 -0.59518621 -0.98168874]
 [ 1.60333227 -1.09367694 -1.20924728  1.48823276  2.03573887]
 [ 0.45955915 -0.82683123 -0.58358247 -1.505167   -1.87670635]
 [ 0.95909709  0.52594861  0.57428698  0.34886771 -0.78108775]]
"""


arr = np.random.randint(1,8 )
"""
[3]
"""
arr = np.random.randint(1,8 , 2 )
"""
[3 5]
"""

arr = np.arange(5)
"""
[0 1 2 3 4]
"""
arr = np.random.randint(1,8 , 5 )
print(arr)
print(arr.max())
print(arr.min())

print(arr.argmax()) # max index position
print(arr.argmin())

"""
[3 2 2 2 3]
3
2
0
1
"""

arr = np.arange(25)

"""
[ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24]
"""

arr = np.arange(25)
arr = arr.reshape(5,5)
print(arr.dtype) # int64
arr = arr.shape # (5,5)

"""
[[ 0  1  2  3  4]
 [ 5  6  7  8  9]
 [10 11 12 13 14]
 [15 16 17 18 19]
 [20 21 22 23 24]]
 
 
 (5, 5)
"""