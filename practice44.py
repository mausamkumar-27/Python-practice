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


# import os

# # 4a. Safe path jodna (macOS/Linux par '/' lagata hai)
# target = os.path.join("os_lab", "demo_folder")
# os.makedirs(target, exist_ok=True)
# print("4a. Created:", target)

# # 4b. Folder ka naam badalna (rename)
# renamed = os.path.join("os_lab", "renamed_folder")
# if os.path.exists(target) and not os.path.exists(renamed):
#     os.rename(target, renamed)
#     print("4b. Renamed to:", renamed)

# # 4c. Empty folder delete karna (os.rmdir)
# if os.path.exists(renamed):
#     os.rmdir(renamed)
#     print("4c. Deleted empty folder:", renamed)
#     print("    Exists now?:", os.path.exists(renamed))


# import os

# # 1. Folder banana (os_lab ke andar)
# target = os.path.join("os_lab", "demo_folder")
# os.makedirs(target, exist_ok=True)
# print("1. Created:", target)

# # 2. Folder ka naam badalna (rename)
# renamed = os.path.join("os_lab", "renamed_folder")
# if os.path.exists(target) and not os.path.exists(renamed):
#     os.rename(target, renamed)
#     print("2. Renamed to:", renamed)

# import os

# folder = os.path.join("os_lab", "renamed_folder")

# if os.path.exists(folder):
#     os.rmdir(folder)
#     print("Deleted:", folder)

# print("Exists after rmdir?:", os.path.exists(folder))

# import os

# # 5a. Ek chhoti test file banana (os_lab/sub1 ke andar)
# sample_file = os.path.join("os_lab", "sub1", "sample.txt")
# with open(sample_file, "w", encoding="utf-8") as f:
#     f.write("OS lab test line\n")
# print("5a. Created file:", sample_file)
# print("    Size (bytes):", os.path.getsize(sample_file))

# # 5b. Poora directory tree scan karna (os.walk)
# print("5b. Walking os_lab:")
# for root, dirs, files in os.walk("os_lab"):
#     print(f"    root={root} | dirs={dirs} | files={files}")

# # 5c. Sirf file delete karna (os.remove)
# if os.path.exists(sample_file):
#     os.remove(sample_file)
#     print("5c. Removed file:", sample_file)
#     print("    Exists now?:", os.path.exists(sample_file))

# try:
#     num = int(input("Enter index: "))
#     arr = [6, 3]
#     print(arr[num])
# except ValueError:
#     print("Not an integer")
# except IndexError:
#     print("Index out of range")
# except Exception as e:
#     print("Unexpected:", e)

# def read_num(raw):
#     try:
#         num = int(raw)
#         print("1. Inside try (valid)")
#         return num
#     except ValueError:
#         print("1. Inside except (invalid)")
#         return -1
#     finally:
#         print("2. Inside finally (always runs before exit)")

# # Test 1: Valid input
# res1 = read_num("42")
# print("Result 1:", res1)

# print("-" * 25)

# # Test 2: Invalid input
# res2 = read_num("abc")
# print("Result 2:", res2)

