num = int(input("Enter a number: "))
temp = num
sum_val = 0
product = 1

while temp > 0:
    digit = temp % 10
    sum_val += digit
    product *= digit
    temp //= 10

if sum_val == product:
    print("Spy Number")
else:
    print("Not a Spy Number")