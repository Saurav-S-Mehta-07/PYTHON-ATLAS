# basic operations on string

# concatenation
str = "hello" + " world"
print(str)

#length
str = "saurav"
print(len(str))



str1 = "hello"
str2 = " world"
str3 = str1 + str2
print(str3)
print(len(str1), len(str2), len(str3))


print("basic operations \n in string")
print(str1 + " " + str2)


# indexing

name = "saurav singh mehta"
print(name[0])

# name[0] = 'g' # error (not allowed) (string is immutable in python)
print(name)


# slicing
str = "saurav singh mehta"
print(str[1:4])
print(str[:4])
print(str[1:])

# negative str
str = "apple"
print(str[-3:-1])
