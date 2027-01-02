# class

class Student:
    name = "saurav singh mehta"

print(Student)
print(type(Student))
print(Student.name)


s1 = Student()
s2 = Student()

print(s1.name)
print(s2.name)

s1.name = "gaurav"

print(s1.name)
print(s2.name)

s3 = Student()
print(s3.name)


Student.name = "Krishna"

print(s1.name)
print(s2.name)
print(s3.name)
print(Student.name)

s4 = Student()
print(s4.name)