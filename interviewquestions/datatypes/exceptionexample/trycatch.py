x=5
def calculate():
    try:
        x=10
        return x
    finally:
        x = 20


print(calculate())
