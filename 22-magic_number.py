num = int(input("Enter a number: "))

while num > 9:
    sum_val = 0
    while num > 0:
        sum_val += num % 10
        num //= 10
    num = sum_val

if num == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")