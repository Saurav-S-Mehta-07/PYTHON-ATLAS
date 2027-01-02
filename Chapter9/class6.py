# static method

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    @staticmethod
    def print_hello():
        print("Hello")
    def say_hello(self):
        print(f"hello {self.name}")

s1 = Student("saurav",20)
s1.print_hello()
s1.say_hello()
