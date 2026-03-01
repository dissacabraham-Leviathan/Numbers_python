num = int(input("Enter a number: "))
sum_val = 0

for i in range(1, num):
    if num % i == 0:
        sum_val += i

if sum_val < num:
    print("Deficient Number")
else:
    print("Not a Deficient Number")