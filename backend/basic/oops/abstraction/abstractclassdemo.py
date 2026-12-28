from abc import ABC, abstractmethod

class Employee:

  @abstractmethod
  def display(self):
      pass

class Department(Employee):
    def display(self):
        return f"Hello"


department = Department()
print(department.display())