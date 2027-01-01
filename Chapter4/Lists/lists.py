# lists
marks = [87,99,100,93]
student = ["karan", 39, "delhi"]

print(marks, type(marks))
print(student, type(marks))


print(student[0], len(student))

marks[0] = 100
print(marks)


#slicing

marks = [33, 22, 44, 19, 39, 10, 10]

print(marks[1:4])
print(marks[0:4])
print(marks[:4])
print(marks[1:])
print(marks[0:100])
print(marks[1:0])
print(marks[:-1])
print(marks[-1:])