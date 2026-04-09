from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary   # encapsulated

    @abstractmethod
    def work(self):
        pass

    def get_salary(self):
        return self.__salary


class Developer(Employee):
    def work(self):
        print(f"{self.name} is coding")


class Manager(Employee):
    def work(self):
        print(f"{self.name} is managing team")


e1 = Developer("Karthik", 50000)
e2 = Manager("Sneha", 70000)

e1.work()
print("Salary:", e1.get_salary())

e2.work()
print("Salary:", e2.get_salary())