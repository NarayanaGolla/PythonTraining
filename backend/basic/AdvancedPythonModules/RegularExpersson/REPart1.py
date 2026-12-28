import re
text = "The agent's phone number is 408-555-1234. Call soon!"


pattern = 'phone'
match = re.search(pattern , text)
print(match.span()) #(12,17)

print(match.start())
print(match.end())

text = "my phone once, my phone twice"
match = re.search(pattern , text)
matches = re.findall(pattern , text)

print(len(matches))

for match in re.finditer(pattern , text):
    print(match.span())
    print(match.group())