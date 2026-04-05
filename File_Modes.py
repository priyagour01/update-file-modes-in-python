# File Modes define how a file is opened (read, write, append, etc).
# File Modes batate h ki file ko kis trha open karna h (read, write, append, etc).
# Mode	     Meaning
# r	           Read
# w	           Write (overwrite)
# a	           Append
# x	           Create new file
# rb	       Read binary
# wb	       Write binary

file = open("data.txt", "w")
file.write("Hello Python")
file.close()

file = open("data.txt", "r")
print(file.read())
file.close()

file = open("data.txt", "a")
file.write("\nWelcome Priya")
file.close()

file = open("newfile.txt", "x")
file.write("New File Created")
file.close()

file = open("data.txt", "rb")
print(file.read())
file.close()

file = open("binary.txt", "wb")
file.write(b"Hello Binary")
file.close()

with open("data.txt", "r") as file:
    print(file.read())
