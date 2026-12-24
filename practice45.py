# 1. Write mode ("w") — file nahi hai to banayega; hai to purana data erase karega
# f = open("notes_demo.txt", "w", encoding="utf-8")
# f.write("Line 1: Python File IO\n")
# f.write("Line 2: Write mode\n")
# f.close()  # manual close zaroori hai jab 'with' na ho

# # 2. Read mode ("r") — file na ho to FileNotFoundError deta hai
# f = open("notes_demo.txt", "r", encoding="utf-8")
# data = f.read()
# f.close()

# print("Read output:\n" + data)

# 2a. Append mode ("a") — purana data safe rahega, end mein nayi line judegi
# with open("notes_demo.txt", "a", encoding="utf-8") as f:
#     f.write("Line 3: Appended safely\n")

# # Verify append
# with open("notes_demo.txt", "r", encoding="utf-8") as f:
#     print("After append:\n" + f.read())

# # 2b. Exclusive create mode ("x") — file pehle se ho to FileExistsError dega
# try:
#     with open("notes_demo.txt", "x", encoding="utf-8") as f:
#         f.write("Ye nahi likha jayega\n")
# except FileExistsError:
#     print("x mode blocked: notes_demo.txt pehle se exist karta hai!")

# 4a. writelines() — list of strings ek saath likhna (newline khud dena padta hai)
# fruits = ["Line 1: Apple\n", "Line 2: Banana\n", "Line 3: Cherry\n"]
# with open("fruits_demo.txt", "w", encoding="utf-8") as f:
#     f.writelines(fruits)

# # 4b. Large-file safe pattern: while True + readline()
# print("4b. Reading fruits_demo.txt line-by-line:")
# with open("fruits_demo.txt", "r", encoding="utf-8") as f:
#     while True:
#         line = f.readline()
#         if not line:   # EOF par "" aata hai
#             break
#         print("   ", line, end="")

# # 4c. Quick verification of cursor at EOF
# with open("fruits_demo.txt", "r", encoding="utf-8") as f:
#     f.read()
#     print("\n4c. Second read() at EOF:", repr(f.read()))