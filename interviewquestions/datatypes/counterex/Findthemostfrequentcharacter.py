# Program using Dictionary

name = "programming"

count = {}

for char in name:
    count[char] = count.get(char, 0) + 1

max_count = max(count.values())

for char, frequency in count.items():
    if frequency == max_count:
        print(char, frequency)
        break