import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if math.gcd(a, b) == 1:
    print("Co-prime Numbers")
else:
    print("Not Co-prime")