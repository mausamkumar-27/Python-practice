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

try:
    x = int("abc")        # ValueError aayega
except ZeroDivisionError: # Ye sirf ZeroDivisionError pakdega
    print("Zero error")