# file I/O in python

# open file
f = open("students.txt", "w")

# write on file
f.write("this is first line")

# read from file
f = open("students.txt","r")
data = f.read()
print(data)
# close file
f.close()

