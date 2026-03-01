num = int(input("Enter a number: "))
i = 1

while (i*(i+1))//2 < num:
    i += 1

if (i*(i+1))//2 == num:
    print("Triangular Number")
else:
    print("Not a Triangular Number")