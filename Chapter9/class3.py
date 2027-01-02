# constructor 2

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("saurav", 20)
s2 = Student("mayank", 22)

print(s1.name)
print(s1.age)


# default constructor
class DemoStudent:
    def __init__ (self):
        pass

# parameterized constructors
class Student2:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

s1 = Student2("saurav", 20, 100)
