import os

# 1. Current folder ka exact path dekhna
cwd = os.getcwd()
print("1. Current Folder:", cwd)

# 2. Is folder ke andar ki saari files aur folders ki list
items = os.listdir()
print("2. Total items:", len(items))
print("   List:", items)