# 1. Write mode ("w") — file nahi hai to banayega; hai to purana data erase karega
f = open("notes_demo.txt", "w", encoding="utf-8")
f.write("Line 1: Python File IO\n")
f.write("Line 2: Write mode\n")
f.close()  # manual close zaroori hai jab 'with' na ho

# 2. Read mode ("r") — file na ho to FileNotFoundError deta hai
f = open("notes_demo.txt", "r", encoding="utf-8")
data = f.read()
f.close()

print("Read output:\n" + data)