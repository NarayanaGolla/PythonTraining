"""

In Python, is and == are comparison operators, but they check two different things.
- == checks value equality (whether two objects have the same value).
- is checks object identity (whether two variables refer to the exact same object in memory).
"""

a = [10, 20, 30]
b = [10, 20, 30]

print(a == b) # True

a = [10, 20, 30]
b = [10, 20, 30]

print(a is b) # False


a = [10, 20, 30]
b = a

print(a == b)
print(a is b)

print(id(a))
print(id(b))


a = [10, 20, 30]
b = a

b.append(40)

print(a)
print(b)

print(a is b)

"""
[10, 20, 30, 40]
[10, 20, 30, 40]
True
"""