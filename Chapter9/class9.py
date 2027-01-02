# private 

class Account:
    def __init__(self, name, number, password):
        self.name = name
        self.number = number
        self.__password = password

    def print_password(self):
        print(self.__password)

    # private method
    def __reset_password(self, new_pass):
        self.__password = new_pass

    def set_new_password(self, new_pass):
        self.__reset_password(new_pass)
    

s1 = Account("saurav", 9911, "saurav@123")
print(s1.name)
print(s1.number)
# print(s1.__password) # error
s1.print_password()


# s1.__reset_password("saurav@321") # error
s1.set_new_password("saurav@321")

s1.print_password()