num = int(input("Enter a number: "))
power = len(str(num))
if sum(int(d)**power for d in str(num)) == num:
    print("Narcissistic Number")
else:
    print("Not Narcissistic")