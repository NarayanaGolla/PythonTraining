from functools import lru_cache

@lru_cache(maxsize=3)
def calculate_square(n):
    print("Calculating...")
    return n * n


print(calculate_square(5))
print(calculate_square(5))
print(calculate_square(10))

print(calculate_square.cache_info())


"""
Calculating...
25
25
Calculating...
100

CacheInfo(hits=1, misses=2, maxsize=3, currsize=2)
"""