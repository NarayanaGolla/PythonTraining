my_list = [10, 20, 30]

print(id(my_list))

my_list.append(40)

print(my_list)
print(id(my_list))


def add_employee(name, employees=[]):
    employees.append(name)
    return employees


print(add_employee("Rahul"))
print(add_employee("Priya"))
print(add_employee("Amit"))

"""
['Rahul']
['Rahul', 'Priya']
['Rahul', 'Priya', 'Amit']
"""

def add_employee(name, employees=None):

    if employees is None:
        employees = []

    employees.append(name)

    return employees


print(add_employee("Rahul"))
print(add_employee("Priya"))
print(add_employee("Amit"))

"""

"""