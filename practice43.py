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

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass  # Child class ko ye method implement karna hi padega

# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r

#     def area(self):
#         return 3.14 * self.r * self.r

# # s = Shape()   # TypeError! Abstract class ka object nahi ban sakta
# c = Circle(5)
# print(c.area()) # Output: 78.5

# from abc import ABC, abstractmethod

# # 1. Abstract Class (Blueprint / Contract)
# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass  # Har payment method ko apna pay() likhna hi padega

# # 2. Child Class 1 — UPI
# class UPI(Payment):
#     def pay(self, amount):
#         print(f"Paid Rs {amount} via UPI (PIN verified).")

# # 3. Child Class 2 — Card
# class CreditCard(Payment):
#     def pay(self, amount):
#         print(f"Paid Rs {amount} via Credit Card (OTP verified).")

# # Common function — isko farq nahi padta andar UPI hai ya Card
# def checkout(payment_method, amount):
#     payment_method.pay(amount)

# # Usage
# checkout(UPI(), 500)
# checkout(CreditCard(), 1200)

# import os

# # 1. Current working directory dekhna (abhi kis folder mein ho)
# print(os.getcwd())

# # 2. Kisi folder ke andar ki files/folders ki list
# print(os.listdir())

# # 3. Naya folder banana
# os.mkdir("notes")              # Single folder (agar pehle se ho to FileExistsError)
# os.makedirs("a/b/c", exist_ok=True)  # Nested folders (error nahi dega agar exist kare)

# # 4. Working directory change karna
# os.chdir("notes")

# # 5. Folder delete karna
# os.rmdir("notes")              # Sirf KHAALI (empty) folder delete karta hai
# math_tools.py
def square(n):
    return n * n

if __name__ == "__main__":
    # Sirf direct run par chalega, import karne par nahi
    print(square(4))