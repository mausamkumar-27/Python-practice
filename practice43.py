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

arr = [6, 3]  # valid index sirf 0 aur 1 hain

try:
    num = int(input("Enter an integer: "))
    print(arr[num])
except ValueError:
    print("Input integer nahi hai!")
except IndexError:
    print("Index range se bahar hai!")
except Exception as e:
    print(f"Koi aur error aa gaya: {e}")