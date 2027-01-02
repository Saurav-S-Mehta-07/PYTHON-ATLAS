# list comprehension
list = [i*i for i in range(6)]
print(list)


list = [i * i for i in range(6) if i % 2 == 0]
print(list)


list = [-2, -3, 0, 3, 2, 5, -1, -12]
list = [0 if val < 0 else val for val in list]
print(list)

words = ["abc", "xyz", "saurav","shivam","lmn","karan"]
words = [word.upper() if len(word)>3 else word for word in words]
print(words)