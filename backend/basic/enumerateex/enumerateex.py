names = ["John", "David", "Ravi"]

for i in range(len(names)):
    print(i, names[i])

for i , name in enumerate(names):
    print(f"{i} , {name}")


names = ["John", "David", "Ravi"]

for index, name in enumerate(names, start=1):
    print(index, name)