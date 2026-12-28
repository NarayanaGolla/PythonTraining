#Using Annotations for Documentation
def greet(name: str = "Guest") -> "A friendly greeting message":
    return f"Hello, {name}!"

print(greet.__annotations__)
print(greet("Narayana"))
# Output: {'na me': <class 'str'>, 'return': 'A friendly greeting message'}