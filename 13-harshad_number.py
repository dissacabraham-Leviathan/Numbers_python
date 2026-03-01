num = int(input("Enter a number: "))
temp = num
sum_val = 0

while temp > 0:
    digit = temp % 10
    sum_val += digit
    temp //= 10

if num % sum_val == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")