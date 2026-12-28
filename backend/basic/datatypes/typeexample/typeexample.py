def my_function(*args):
    print(args)
    print(type(args))

my_function(10, 20, 30)

"""
(10, 20, 30)
<class 'tuple'>
"""

def my_function(*args):
    print(f"args value: {args}")
    print(f"args type: {type(args)}")

my_function(10, 20, 30)

"""
args value: (10, 20, 30)
args type: <class 'tuple'>
"""

"""
In Python, Packing and Unpacking are opposite operations.
- Packing: Collecting multiple values into a single variable.
- Unpacking: Extracting multiple values from a single variable into separate variables.
"""

#1 Packing in Python - grouping multiple values into a tuple.

a = 10
b = 20
c = 30

numbers = a, b, c

print(numbers)
print(type(numbers))
"""
(10, 20, 30)
<class 'tuple'>
"""

#2. Unpacking in Python - extracting values from a collection into individual variables.

numbers = (10, 20, 30)

a, b, c = numbers

print(a)
print(b)
print(c)

"""
10
20
30
"""

#3. Packing and Unpacking using *args

def my_function(*args):
    print(args)
    print(type(args))

my_function(10, 20, 30)

"""
(10, 20, 30)
<class 'tuple'>
"""

#4 Unpacking (* in function call):
def my_function(a, b, c):
    print(a)
    print(b)
    print(c)

numbers = (10, 20, 30)

my_function(*numbers)