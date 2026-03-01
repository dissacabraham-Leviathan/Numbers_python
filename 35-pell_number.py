num = int(input("Enter number: "))
a, b = 0, 1

while a < num:
    a, b = b, 2*b + a

if a == num:
    print("Pell Number")
else:
    print("Not a Pell Number")