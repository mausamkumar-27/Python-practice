# def divide_numbers(a, b):
#     try:
#         result = a / b
#         print("Result calculated:", result)
#         return result
#     except ZeroDivisionError:
#         print("Zero se divide nahi ho sakta.")
#         return None
# divide_numbers(10,0)

# raw = "42x"

# try:
#     num = int(raw)
#     print("Square:", num * num)
# except ValueError:
#     print("Valid integer nahi tha:", raw)

# try:
#     x = int("abc")        # ValueError aayega
# except ZeroDivisionError: # Ye sirf ZeroDivisionError pakdega
#     print("Zero error")

# arr = [6, 3]  # valid index sirf 0 aur 1 hain

# try:
#     num = int(input("Enter an integer: "))
#     print(arr[num])
# except ValueError:
#     print("Input integer nahi hai!")
# except IndexError:
#     print("Index range se bahar hai!")
# except Exception as e:
#     print(f"Koi aur error aa gaya: {e}")

# import re

# text = "Order 4021 placed on 2026-12-23, total Rs 550."

# # 1. re.search() — String mein KAHIN BHI pehla match (Match object ya None)
# m = re.search(r"\d{4}", text)
# print(m.group())   # "4021"

# # 2. re.match() — SIRF string ki START se match karta hai
# print(re.match(r"\d{4}", text))          # None (kyunki start "Order" se hai)
# print(re.match(r"Order", text).group())  # "Order"

# # 3. re.findall() — Saare non-overlapping matches ki list
# print(re.findall(r"\d+", text))  # ['4021', '2026', '12', '23', '550']

# # 4. re.sub() — Pattern ko replace karna (redact / clean)
# print(re.sub(r"\d{4}-\d{2}-\d{2}", "[DATE]", text))
# # "Order 4021 placed on [DATE], total Rs 550."

# # 5. re.split() — Pattern ke basis par todna
# print(re.split(r"\s+", "a   b\tc  d"))  # ['a', 'b', 'c', 'd']

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass  # Child class ko ye method implement karna hi padega

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r

# s = Shape()   # TypeError! Abstract class ka object nahi ban sakta
c = Circle(5)
print(c.area()) # Output: 78.5