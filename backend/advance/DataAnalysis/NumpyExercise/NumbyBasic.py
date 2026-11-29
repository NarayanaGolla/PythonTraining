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