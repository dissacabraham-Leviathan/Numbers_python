num = int(input("Enter a number: "))
square = num * num
sum_val = 0

while square > 0:
    digit = square % 10
    sum_val += digit
    square //= 10

if sum_val == num:
    print("Neon Number")
else:
    print("Not a Neon Number")