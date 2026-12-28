class Employee:

    def __new__(cls, *args, **kwargs):
        print("Creating instance")
        # Pass only the class type to super().__new__()
        instance = super().__new__(cls)
        return instance

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

    def __str__(self):
        return f"Employee Name: {self.name}, Salary: {self.salary}"


employee = Employee("Narayana" , 20)
print(employee)
