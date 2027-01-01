# default parameters

def func1(a,b):
    print(a+b)
# func1() # error (passing no arguments)

def func2(a=4,b=2):
    print(a+b)
func2()

def func3(a, b=3):
    print(a*b)
func3(2)

# def func4(a=3,b):
#     print(a*b)
# func4(8) # error