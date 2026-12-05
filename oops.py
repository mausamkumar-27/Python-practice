'''class Employee:
    name="Mausam Kumar"
    language="Python"
    salary="120000"
o=Employee()
print(f"{o.name} works in {o.language} and earns {o.salary}.")'''
'''class Employee:
    name="Mausam Kumar"
    language="Python"
    salary="120000"
    def name1(self):
        print(f"{self.name}")
    def info(self):
        print(f"Work in {self.language} and Salary is {self.salary}")
o=Employee()
o.name1()
o.info('''
'''class calculator:
    last="mausam"
    
    def add(self,a,b):
        result=a+b
        print(f"Sum:{result}")
    def difference(self,c,d):
        result=c-d
        print(f"Difference:{result}")
    def multiply(self,e,f):
        result=e*f
        print(f"Product:{result}")
p=calculator()
p.add(10,5)
p.difference(20,2)
p.multiply(7,5)
print(f"{p.last}")'''
'''class student:
    def set_name(self,name):
        self.name=name
    def greet(self):
        print(f"Hello,My name is {self.name}.")
s1=student()
s2=student()
s1.set_name("Mausam Kumar")
s2.set_name("Rahul Bera")
s1.greet()
s2.greet()'''

'''class student:
    def __init__(self,name="ANONYMOUS",branch="CSE"):
        self.name=name
        self.branch=branch
s1=student("Mausam")
print(s1.name,s1.branch)
s2=student()
print(s2.name,s2.branch)'''

'''class course:
    def __init__(self,title,duration):
        self.title=title
        self.duration=duration
    def details(self):
        print(f"Title:{c1.title} & Duration:{c1.duration}")
c1=course("Java","4 Months")
c1.details()'''
'''class product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def total_cost(self):
        print(f"Total Cost:{self.price*self.quantity}")
p1=product("Pen",20,10)
p2=product("Notebook",50,10)
p1.total_cost()
p2.total_cost()'''

'''class person:
    def __init__(self,name,age):
        self.name=name
        self._age=age
    @property
    def age(self):
        return self._age
    @ age.setter
    def age(self,new_age):
        if new_age<0:
            print("Error:Age cant be negative!")
        else:
            self._age=new_age
            print("Age updated successfully")
p1=person("Mausam",19)
print(p1.age)
p1.age=-5
print(p1.age)
p1.age=30
print(p1.age)'''

'''class BankAccount:
    def __init__(self,holder_name,balance):
        self.holder_name=holder_name
        self._balance=balance
    @property
    def mac(self):
        return self._balance
    @mac.setter
    def mac(self,new_balance):
        if new_balance<0:
            print("Error")
        else:
            self._balance=new_balance
            print("Confirmation")
a1=BankAccount("Mausam",-50000)
p=a1.balance
print(p)
a1.balance=-5999
print(a1.balance)
a1.mac=20000
print(a1.mac)'''

'''class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def show_details(self):
        print(f"Employee Name:- {self.name},ID:- {self.id}")
class Programmer(Employee):
    def __init__(self,name,id,language):
        super().__init__(name,id)
        self.language=language
    def show_language(self):
        print(f"{self.name} codes in {self.language}")
p1=Programmer("Mausam",101,"Python")
p1.show_details()
p1.show_language()'''

class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def show_info(self):
        print(f"Brand:{self.brand}, Speed:{self.speed}")
class ElectricCar(Vehicle):
    def __init__(self,brand,speed,battery_range):
        super().__init__(brand,speed)
        self.battery_range=battery_range
    def show_info(self):
        #super().show_info()
        print(f"Battery Range:{self.battery_range}")
e=ElectricCar("Tata Nexon",250,"500 km")
e.show_info()