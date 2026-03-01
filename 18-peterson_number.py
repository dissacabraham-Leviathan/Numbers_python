import math

num = int(input("Enter a number: "))
temp = num
sum_val = 0

while temp > 0:
    digit = temp % 10
    sum_val += math.factorial(digit)
    temp //= 10

if sum_val == num:
    print("Peterson Number")
else:
    print("Not a Peterson Number")