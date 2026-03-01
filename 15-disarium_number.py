num = int(input("Enter a number: "))
temp = num
length = len(str(num))
sum_val = 0

for i, digit in enumerate(str(num)):
    sum_val += int(digit) ** (i + 1)

if sum_val == num:
    print("Disarium Number")
else:
    print("Not a Disarium Number")