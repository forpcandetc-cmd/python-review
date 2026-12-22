#Tamrin 1

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0 :
            self.balance += amount
            return f"Your Balance is {self.balance} Now" 
        return "Amount Bayad Mosbat Bashe"
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Your Balance is {self.balance} Now")
            return True
        return False
    def __str__(self):
        return f"Your name is {self.owner} and Your Balance is {self.balance}"

ali = BankAccount('ali',1000)
print(ali.deposit(500))
print(ali.deposit(-500))
print(ali.withdraw(1000))
print(ali.withdraw(500))
print(ali.withdraw(1000))
print(ali)
        
#Tamrin 2

class Employee :
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

class Manager(Employee):
    def __init__(self, name, salary,bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def annual_salary(self):
        return self.salary * 12 + self.bonus
    

employee1 = Employee("Ali", 5000)
manager1 = Manager("Reza", 8000, 20000)

print(employee1.annual_salary())
print(manager1.annual_salary())





#Tamrin 3 
from dataclasses import dataclass
@dataclass
class Book :
    title : str
    author : str
    pages : int
    def __str__(self):
        return f'esm ktab hst {self.title} va nvisnde hst {self.author} va tedad Safeha hst {self.pages}'

books = [
    Book("Ketab A", "Nevisande A", 300),
    Book("Ketab B", "Nevisande B", 200),
    Book("Ketab C", "Nevisande C", 150),
]

for book in books:
    print(book)
