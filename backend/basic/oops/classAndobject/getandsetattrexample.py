class Employee:
    def __init__(self):
        self.name = "Narayana"
        self.salary = 50000

emp = Employee()

print(getattr(emp, "name"))
print(getattr(emp, "salary"))


class Employee:
    def __init__(self):
        self.name = "Narayana"
        self.salary = 50000

emp = Employee()

setattr(emp, "salary", 70000)
setattr(emp, "department", "IT")

print(emp.salary)
print(emp.department)

#Real-time example: Dynamic configuration

class AIAgent:
    def __init__(self):
        self.name = "Research Agent"
        self.model = "GPT"
        self.temperature = 0.7

agent = AIAgent()

# Read dynamically
attribute = "model"

print(getattr(agent, attribute))

# Update dynamically
setattr(agent, "model", "Claude")

print(getattr(agent, "model"))

"""
GPT
Claude
"""

class Student:
    name = "Ravi"
    age = 25

s = Student()

setattr(s, "age", 30)

print(getattr(s, "age"))
print(getattr(s, "name"))