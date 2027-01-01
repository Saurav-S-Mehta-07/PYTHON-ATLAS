# print element of a list

list = ["saurav", "shrey", "shivam", "shubham", "shiva"]

def printList(list,n, i):
    if(i>=n):
        return
    print(list[i], end=" ", sep=", ")
    printList(list,n,i+1)

printList(list, len(list), 0)