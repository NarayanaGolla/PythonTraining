#Using Dictionary (Recommended)
name = "swiss"

count = {}

for char in name:
    count[char] = count.get(char, 0) + 1

for char in name:
    if count[char] == 1:
        print("First non-repeating character:", char)
        break
else:
    print("No non-repeating character found")