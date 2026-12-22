# class Employee:
#     def __init__(self, name, role):
#         self.name = name
#         self.role = role

#     def work(self):
#         print(f"{self.name} works as {self.role}")


# class Programmer(Employee):
#     def __init__(self, name, language):
#         super().__init__(name, "Programmer")
#         self.language = language

#     def work(self):  # Overriding parent method
#         print(f"{self.name} writes {self.language} code")


# staff = [Employee("Rohan", "HR"), Programmer("Mausam", "Python")]
# for person in staff:
#     person.work()  # Same call, different output per object

# class Fraction:
#     def __init__(self, n, d):
#         self.num = n
#         self.den = d

#     def __str__(self):
#         return f"{self.num}/{self.den}"

#     def __add__(self, other):
#         return Fraction(
#             self.num * other.den + other.num * self.den,
#             self.den * other.den,
#         )

# class LocalRunner:
#     def run(self):
#         return "Running script locally"

# class CloudRunner:
#     def run(self):
#         return "Running script on AWS"

# def execute(runner):
#     print(runner.run())  # Sirf .run() exist hona chahiye

# execute(LocalRunner())
# execute(CloudRunner())

class Math:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c

m = Math()
print(m.add(2, 3, 4))  # 9
print(m.add(2, 3,5))     # TypeError: missing 1 required positional argument: 'c'