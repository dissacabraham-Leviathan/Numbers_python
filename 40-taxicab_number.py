num = int(input("Enter number: "))
count = 0

for a in range(1, int(num**(1/3))+1):
    for b in range(a, int(num**(1/3))+1):
        if a**3 + b**3 == num:
            count += 1

if count >= 2:
    print("Taxicab Number")
else:
    print("Not Taxicab Number")