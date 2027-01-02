# inheritence
class Car:
    color = "black"
    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stopped")


class Toyota(Car):
    def __init__(self, name):
        self.name = name

car1 = Toyota("fortuner")
car2 = Toyota("prius")

print(car1.name)
car1.start()
print(car1.color)



class Father:
    eye_color = "blue"
class Mother:
    hair_color = "brown"
class Child(Father, Mother):
    def __init__(self,name):
        self.name = name
    def print_hair_color(self):
        print(self.hair_color)

ch = Child("mayank")
print(ch.name, ch.hair_color, ch.eye_color)
ch.print_hair_color()