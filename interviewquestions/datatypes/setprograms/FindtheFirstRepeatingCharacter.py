name = "swiss"

seen = set()

for char in name:
    if char in seen:
        print("First repeating character:", char)
        break
    seen.add(char)
else:
    print("No repeating character found")


"""
First repeating character: s
"""
#Using Dictionary
name = "swiss"

count = {}

for char in name:
    count[char] = count.get(char, 0) + 1

for char in name:
    if count[char] > 1:
        print("First repeating character:", char)
        break
else:
    print("No repeating character found")