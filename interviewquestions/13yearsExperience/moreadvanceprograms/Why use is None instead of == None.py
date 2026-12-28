"""

- None is a singleton object in Python.
- is None checks whether the variable references that exact singleton.
- It avoids unexpected equality behavior from custom classes.
"""
value = None

if value is None:
    print("No value available")