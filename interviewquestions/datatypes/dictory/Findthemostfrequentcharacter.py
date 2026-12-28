name = "programming"

count = {}

for char in name:
    count[char] = count.get(char, 0) + 1

max_char = max(count, key=count.get)

print("Most frequent character:", max_char)
print("Frequency:", count[max_char])

"""
Most frequent character: r
Frequency: 2
"""

#Using Counter

from collections import Counter

name = "programming"

count = Counter(name)

char, frequency = count.most_common(1)[0]

print("Most frequent character:", char)
print("Frequency:", frequency)