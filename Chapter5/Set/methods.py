# set methods

set = {1,2,3,3,4}
print(set)
set.add(9)
print(set)
set.remove(1) 
print(set)
set.clear()
print(set)

set = {1,2,3,3,4}
set.pop() # remove a random value
print(set)


set1 = {1,2,3,4}
set2 ={3,4,5,5}
set3 = set1.union(set2)
print(set3)
set3 = set1.intersection(set2)
print(set3)