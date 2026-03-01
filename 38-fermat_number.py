num = int(input("Enter number: "))
n = 0

while (2**(2**n) + 1) < num:
    n += 1

if (2**(2**n) + 1) == num:
    print("Fermat Number")
else:
    print("Not a Fermat Number")