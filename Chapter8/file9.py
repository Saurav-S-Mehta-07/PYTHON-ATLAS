# file containing numbers separated by comman, print the count of even numbers

def get_data():
    with open("numbers.txt", "r") as f:
        data = f.read()
        numbers = data.split(",")
        return numbers

def get_numerical(data):
    numbers = []
    for num  in data:
        numbers.append(int(num))
    return numbers

def count_even(data):
    count = 0
    for num in data:
        if(num%2 == 0):
            count+=1
    return count


data = get_data()
numbers = get_numerical(data)
count = count_even(numbers)

print(f"total even number in the file is {count}")
    