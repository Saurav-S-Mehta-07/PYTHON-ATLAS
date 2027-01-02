# delete object and its properties

class Student:
    school = "ABC public scholl"
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("saurav",20)
print(s1.name, s1.age)

del s1.name
# print(s1.name) # error

s1.name = "mayank"

print(s1.name)

del s1

# print(s1) # error
