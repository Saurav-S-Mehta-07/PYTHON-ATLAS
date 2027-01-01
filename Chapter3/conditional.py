# if-elif-else

# voting system

age = int(input("enter your age : "))

if(age > 100 or age <= 0):
    print("try again! with valid age")
elif(age>=18):
    print("eligible to vote")
else:
    print("you're a kid now! not eligible to vote")