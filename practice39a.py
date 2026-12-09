'''class CollegeStudent:
    college_name="LPU"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_college(cls,new_college):
        cls.college_name=new_college
s1=CollegeStudent("Mausam Kumar")
#s2=CollegeStudent("Rahul Kumar")
print(s1.college_name)
CollegeStudent.change_college("IIT Bombay")
print(s1.college_name)'''

'''class Bank:
    interest_rate=4.0
    def __init__(self,customer_name):
        self.customer_name=customer_name
    @classmethod
    def update_interest_rate(cls,new_rate):
        cls.interest_rate=new_rate
c1=Bank("Mausam Kumar")
c2=Bank("Rahul Kumar")
print(c1.interest_rate,c2.interest_rate)
Bank.update_interest_rate(6.5)
print(c1.interest_rate,c2.interest_rate)'''

'''class StudentHelper:
    @staticmethod
    def calculate_percentage(total_marks,max_marks):
        return (total_marks/max_marks)*100
    def is_eligible(cgpa):
        if cgpa>=7.5:
            return True 
        else:
            return False
a=StudentHelper.calculate_percentage(410,500)
b=StudentHelper.is_eligible(8.2)
c=StudentHelper.is_eligible(6.2)
print(a,b,c)'''

'''class Employee:
    company_name="Tech Solution"
    raised_percentage=1.05
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def show_details(self):
        print(f"Name:{self.name},Salary:₹{self.salary},Company:{Employee.company_name}")
e1=Employee("Mausam Kumar",50000)
e2=Employee("Rahul Kumar",60000)
print(e1.name)
print(e2.name)
print(e1.company_name)
print(Employee.company_name)
Employee.company_name="Global Tech"
print(e1.company_name)
print(e2.company_name)
e1.company_name="Custom Corp"
print(e1.company_name,e2.company_name,Employee.company_name)'''

class Person:

  def __init__(self, name, age):
    self.name = name
    self.age = age

  def greet(self):
    print("Hello!")


p = Person("Mausam", 20)

# Using dir() to see all attributes and methods available to object 'p'
print(dir(p))