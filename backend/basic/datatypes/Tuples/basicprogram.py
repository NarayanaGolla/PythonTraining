my_tuple = (10, 20, 30)

#my_tuple[0] = 100

"""
TypeError: 'tuple' object does not support item assignment
"""

my_tuple = (10, 20, [30, 40])

my_tuple[2].append(50)

print(my_tuple)

"""
(10, 20, [30, 40, 50])
"""