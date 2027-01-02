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