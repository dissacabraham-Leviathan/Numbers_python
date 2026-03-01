num = int(input("Enter number: "))
square_free = True

for i in range(2, int(num**0.5)+1):
    if num % (i*i) == 0:
        square_free = False
        break

if square_free:
    print("Square-Free Number")
else:
    print("Not Square-Free")