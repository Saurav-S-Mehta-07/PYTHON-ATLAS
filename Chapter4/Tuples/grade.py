# WAP to count the number of students with the "A" grade

tup = ("C", "D", "A", "A", "B","B","A")

res = tup.count("A")
print(f"there are {res} students with grade A")

# store this tuple in list
list = list(tup)
print(list)

# method2
list = []
n = len(tup)
for i in range(0,n,1):
    list.append(tup[i])
print(list)

