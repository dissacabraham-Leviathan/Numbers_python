import math

num = int(input("Enter a number: "))
check = num + 1
root = int(math.sqrt(check))

if root * root == check:
    print("Sunny Number")
else:
    print("Not a Sunny Number")