num = int(input("Enter number : "))
p = 1

while(2**p - 1) < num:
    p += 1

if(2**p -1) == num:
    print("Mersenne Number")
else:
    print("Not a mersenne number")