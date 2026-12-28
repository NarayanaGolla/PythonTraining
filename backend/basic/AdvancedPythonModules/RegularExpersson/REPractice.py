import re
phrase = 'There is 3 numbers 34 inside 5 this sentence'
pattern = r'[^\d]'
#pattern = r'[^\d]+'

for match in re.finditer(pattern , phrase):
    print(match.span())
    print(match.group())

