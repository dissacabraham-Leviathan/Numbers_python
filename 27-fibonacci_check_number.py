import math

def is_perfect_square(x):
    s = int(math.sqrt(x))
    return s*s == x

num = int(input("Enter a number: "))

if is_perfect_square(5*num*num + 4) or is_perfect_square(5*num*num - 4):
    print("Fibonacci Number")
else:
    print("Not a Fibonacci Number")