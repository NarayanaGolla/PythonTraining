class Employee:

    def __new__(cls, *args, **kwargs):
        print("Creating instance")
        # Pass only the class type to super().__new__()
        instance = super().__new__(cls)
        return instance


    def display(self):
        print("a = %s " %'12')


employee = Employee()
employee.display()