# a student class that takes name and marks of 3 subjects
#  as arguments in constructor. Then create a method to
#  print the average

def take_input():
    name = input("enter name : ")
    print("enter marks of 3 subjects : ")
    sub1, sub2, sub3 = int(input()),int(input()),int(input())

    return (name, sub1, sub2, sub3)


class Student:
    def __init__(self,name, marks):
        self.name = name
        self.marks = marks

    def calc_avg(self):
        sum = self.marks[0] + self.marks[1] + self.marks[2]
        avg = sum/3
        print(f"average of {self.name}'s marks : {avg}")


name, sub1, sub2, sub3 = take_input()

s1 = Student(name,[sub1,sub2,sub3])

s1.calc_avg()
    