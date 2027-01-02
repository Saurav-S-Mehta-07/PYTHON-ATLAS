# class method

class Person1:
    name = "saurav"
    def changename(self,name):
        self.name = name

p1 = Person1()
p1.changename("rahul")
print(p1.name)
print(Person1.name)


# program to change class attribute

class Person2:
    name = "saurav"
    def changename(self,name):
        Person2.name = name
        """
        or self.__class__name = name
        """

p1 = Person2()
p1.changename("rahul")
print(p1.name)
print(Person2.name)


# program that change the class attribute using class method
class Person:
    name = "saurav"
    @classmethod
    def changename(cls, name):
        cls.name = name

p1 = Person()
p1.changename("mayank")
print(p1.name)
print(Person.name)