# Student class

class Student:
    school = "ABC public school"

    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks

    def get_details(self):
        print(f"name {self.name}, age: {self.age}, marks : {self.marks}, school : {self.school}")

    def set_detials(self,key,value):
        if(key == "name"):
            self.name = value
        elif(key == "age"):
            self.age = value
        else:
            self.marks = value


s1 = Student("saurav", 20, [99,100,98])
s1.get_details()
s1.set_detials("marks",[100,99,100])
s1.get_details()