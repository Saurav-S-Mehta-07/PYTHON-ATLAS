# super method

class Car:
    def __init__(self,type):
        self.type = type
    @staticmethod
    def start():
        print("start")


class ToyotaCar(Car):
    def __init__(self, name,type):
        self.name = name
        super().__init__(type)

car1 = ToyotaCar("fortuner", "electric")
print(car1.name, car1.type)