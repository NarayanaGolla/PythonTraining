def square(n):
    print("Calculating...")
    return n * n

print(square(5))
print(square(5))
print(square(5))

"""
LRU stands for Least Recently Used.

Calculating...
25
Calculating...
25
Calculating...
25

"""

from functools import lru_cache

@lru_cache(maxsize=128)
def square(n):
    print("Calculating...")
    return n * n

print(square(5))
print(square(5))
print(square(5))


"""
Calculating...
25
Calculating...
25
Calculating...
25
Calculating...
25
25
25
"""