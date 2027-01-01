# type conversion

a,b = 1,2.0
sum = a+b # 1.0 + 2.0 = 3.0 (automatic)
print(sum)

# type casting
a,b = 1,"2"
c = int (b)
sum = a+c
print(sum)



a = 1
b = "1.2"
c = float (b)
sum = a+c

# a = 1
# b = "saurav"
# c = float(b) # error (string cannot be converted into float)
# sum = a+c