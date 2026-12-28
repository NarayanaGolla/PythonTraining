employee = {
    "name": "Narayana",
    "salary": 50000
}

print(id(employee))

employee["salary"] = 70000

print(employee)
print(id(employee))