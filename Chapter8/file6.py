# replace python to java

with open("file6.txt", "w") as f:
    f.write("python is a programming language.\n")
    f.write("python is very easy language to learn.\n")
    f.write("python has easy syntax.\n")

with open("file6.txt", "r") as f:
    data = f.read()
    print(data)
    new_data = data.replace("python", "java")
    print(new_data)

with open("file6.txt","w") as f:
    f.write(new_data)