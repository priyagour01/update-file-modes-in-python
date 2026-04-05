# write
with open("test.txt", "w") as f:
    f.write("Line 1")

# append
with open("test.txt", "a") as f:
    f.write("\nLine 2")

# read
with open("test.txt", "r") as f:
    print(f.read())

try:
    with open("data.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("File not found")

finally:
    print("Operation completed")

with open("myfile.txt", "w") as f:
    f.write("Priya")

with open("myfile.txt", "a") as f:
    f.write("\nLearning Python")

with open("myfile.txt", "r") as f:
    print(f.read())    