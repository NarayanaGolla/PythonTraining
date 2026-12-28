original_dict = {"name": "Alice", "age": 25, "skills": ["Python", "Data Science"]}
shallow_copy = original_dict.copy()

# Modifying the shallow copy
shallow_copy["age"] = 26
shallow_copy["skills"].append("Machine Learning")

print("Original dictionary:", original_dict)
print("Shallow copy:", shallow_copy)


"""
Original dictionary: {'name': 'Alice', 'age': 25, 'skills': ['Python', 'Data Science', 'Machine Learning']}
Shallow copy: {'name': 'Alice', 'age': 26, 'skills': ['Python', 'Data Science', 'Machine Learning']}

"""

original_dict = {"name": "Bob", "age": 30, "skills": ["Java", "C++"]}
shallow_copy = dict(original_dict)

# Modifying the shallow copy
shallow_copy["age"] = 31
shallow_copy["skills"].append("C#")

print("Original dictionary:", original_dict)
print("Shallow copy:", shallow_copy)

"""
Original dictionary: {'name': 'Bob', 'age': 30, 'skills': ['Java', 'C++', 'C#']}
Shallow copy: {'name': 'Bob', 'age': 31, 'skills': ['Java', 'C++', 'C#']}

"""

import copy

original_dict = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "Data Science"],
    "education": {
      "degree": "Bachelor's",
      "field": "Computer Science"
   }
}

# Creating a deep copy
deep_copy = copy.deepcopy(original_dict)

# Modifying the deep copy
deep_copy["age"] = 26
deep_copy["skills"].append("Machine Learning")
deep_copy["education"]["degree"] = "Master's"

# Retrieving both dictionaries
print("Original dictionary:", original_dict)
print("Deep copy:", deep_copy)

"""
Original dictionary: {'name': 'Alice', 'age': 25, 'skills': ['Python', 'Data Science'], 'education': {'degree': "Bachelor's", 'field': 'Computer Science'}}
Deep copy: {'name': 'Alice', 'age': 26, 'skills': ['Python', 'Data Science', 'Machine Learning'], 'education': {'degree': "Master's", 'field': 'Computer Science'}}

"""

import copy

# Original employee details
employee = {
    "name": "Narayana",
    "skills": ["Python", "AWS"]
}

# Create shallow and deep copies
shallow_employee = copy.copy(employee)
deep_employee = copy.deepcopy(employee)

shallow_employee["salary"]=1200

# Modify nested list in shallow copy
shallow_employee["skills"].append("Docker")


deep_employee["salary"]=1200

# Modify nested list in deep copy
deep_employee["skills"].append("Kubernetes")

# Print all three dictionaries
print("Original Employee:", employee)
print("Shallow Copy:", shallow_employee)
print("Deep Copy:", deep_employee)

"""
Original Employee: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Docker']}

Shallow Copy: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Docker']}

Deep Copy: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Kubernetes']}


Original Employee: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Docker']}
Shallow Copy: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Docker'], 'salary': 1200}
Deep Copy: {'name': 'Narayana', 'skills': ['Python', 'AWS', 'Kubernetes'], 'salary': 1200}


"""

a = [10, 20, 30]

b = a

b.append(40)

print(a)
print(b)

"""
[10, 20, 30, 40]
[10, 20, 30, 40]
"""