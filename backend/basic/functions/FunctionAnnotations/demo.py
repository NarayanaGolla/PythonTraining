def func_anno() -> int:
    result = "Hello, World"
    assert isinstance(result, int), f"Expected return type 'int', got {type(result)}"
    return result

print(func_anno())  # Will raise an assertion error

"""
AssertionError: Expected return type 'int', got <class 'str'>
"""