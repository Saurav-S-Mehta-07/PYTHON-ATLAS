# list methods

list = [2,1,3]
print(list)
list.append(4)
print(list)

list.sort()
print(list)

list.reverse()
print(list)

list.insert(1,9)
print(list)

list.remove(9) # remove(number)
print(list)

list.pop(0) # pop(index)
print(list)

copy_list = list.copy()
print(copy_list)

list.append(100)
print(list)
print(copy_list)

list.append(100)
print(list.count(100))