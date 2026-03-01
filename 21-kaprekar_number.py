num = int(input("Enter a number: "))
square = str(num * num)
length = len(square)

left = int(square[:length//2] or 0)
right = int(square[length//2:] or 0)

if left + right == num:
    print("Kaprekar Number")
else:
    print("Not a Kaprekar Number")