#1. None
name = None

print(name)
print(type(name))

"""
None
<class 'NoneType'>
"""

if not name:
    print("hello")

"""
flase
"""

#2. Empty string
name1 = ""

print(name1)
print(type(name1))
print(len(name1))

"""
<class 'str'>
0
"""

if not name1:
    print("empty string")

"""
empty string
"""
#3 Empty list

names = []

print(names)
print(type(names))
print(len(names))

"""
<class 'list'>
0
"""

if names:
    print("list")

#4 Important difference in conditions

values = [None, "", []]

for value in values:
    if value is None:
        print("No value")
    elif value == "":
        print("Empty string")
    elif value == []:
        print("Empty list")

"""
No value
Empty string
Empty list
"""