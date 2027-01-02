# property decorator

class Student1:
    def __init__(self,name,eng,hindi,maths):
        self.name = name
        self.eng = eng
        self.hindi = hindi
        self.maths = maths
        self.percent = (eng+hindi+maths) / 3

    def cal_percentage(self):
        self.percent = (self.eng + self.hindi + self.maths) / 3

s1 = Student1("saurav",100,99,98)
print(s1.percent)

s1.eng = 86
s1.cal_percentage()
print(s1.percent)


# method 2 : property decorator

class Student:
    def __init__(self,name,eng,hindi,maths):
        self.name = name
        self.eng = eng
        self.hindi = hindi
        self.maths = maths
        self.percent = (eng+hindi+maths) / 3
    @property
    def cal_percentage(self):
        self.percent = (self.eng + self.hindi + self.maths) / 3

s1 = Student("saurav",100,99,98)
print(s1.percent)
s1.eng = 86
s1.cal_percentage
print(s1.percent)