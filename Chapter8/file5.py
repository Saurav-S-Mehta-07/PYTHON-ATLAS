# practice question

with open("practice.txt", "w") as f:
    f.write("Hi everyone \n we are learning File I/O")
    f.write("Using python")
    f.write("I Like Programming in Python")

with open("practice.txt", "r") as f:
    for line in f.readlines():
        print(line, end=" ", sep=", ")

