text = "programming"

result = {}

for char in text:
    result[char] = result.get(char, 0) + 1

print(result)