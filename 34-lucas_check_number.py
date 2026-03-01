num = int(input("Enter number: "))
a, b = 2, 1

while a < num:
    a, b = b, a + b

if a == num:
    print("Lucas Number")
else:
    print("Not a Lucas Number")