name = input("enter your name : ")
print(name, type(name))

a = input("enter number : ")
print(a, type(a))

# a = a + 1 # error (because a is string ) input() return string
# print(a)

a = int (a) + 1
print(a, type(a))