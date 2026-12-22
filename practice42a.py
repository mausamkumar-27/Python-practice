class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def work(self):
        print(f"{self.name} works as {self.role}")


class Programmer(Employee):
    def __init__(self, name, language):
        super().__init__(name, "Programmer")
        self.language = language

    def work(self):  # Overriding parent method
        print(f"{self.name} writes {self.language} code")


staff = [Employee("Rohan", "HR"), Programmer("Mausam", "Python")]
for person in staff:
    person.work()  # Same call, different output per object