# polymorphism

class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def show_number(self):
        print(f"{self.real} + {self.img}i ")

    def add(self,n2):
        new_real = self.real + n2.real
        new_img = self.img + n2.img
        return Complex(new_real, new_img)

n1 = Complex(3,4)
n1.show_number()

n2 = Complex(5,8)
n2.show_number()

n3 = n1.add(n2)
n3.show_number()