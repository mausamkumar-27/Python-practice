# import os

# # 1. Current folder ka exact path dekhna
# cwd = os.getcwd()
# print("1. Current Folder:", cwd)

# # 2. Is folder ke andar ki saari files aur folders ki list
# items = os.listdir()
# print("2. Total items:", len(items))
# print("   List:", items)

# import os

# # 3. Single folder aur nested folders banana (safe checks ke saath)
# if not os.path.exists("os_lab"):
#     os.mkdir("os_lab")
#     print("3a. Created os_lab")

# os.makedirs("os_lab/sub1/sub2", exist_ok=True)
# print("3b. os_lab/sub1/sub2 exists:", os.path.exists("os_lab/sub1/sub2"))
# print("3c. Is it a dir?:", os.path.isdir("os_lab"))