'''class Employee:
    name="Mausam Kumar"
    language="Python"
    salary="120000"
o=Employee()
print(f"{o.name} works in {o.language} and earns {o.salary}.")'''
class Employee:
    name="Mausam Kumar"
    language="Python"
    salary="120000"
    def name1(self):
        print(f"{self.name}")
    def info(self):
        print(f"Work in {self.language} and Salary is {self.salary}")
o=Employee()
o.name1()
o.info()