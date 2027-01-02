# exception handling

try:
    a = 100
    b = 0
    res = a/b
except Exception as e:
    print(e)

else:
    print("else")

finally:
    print("code executed")
