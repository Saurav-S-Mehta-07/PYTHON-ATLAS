# palindrome list
list1 = [1, "abc", "abc", "abc", 1]

n = len(list1)
flag = True
for i in range(0,int(n/2),1):
    if(list1[i] != list1[n-i-1]):
        print("not a palindrome")
        flag = False
        break

if(flag):
    print("Yes! this list is a palindrome")
