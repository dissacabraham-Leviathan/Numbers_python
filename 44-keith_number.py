num = input("Enter number: ")
digits = [int(d) for d in num]
length = len(digits)

while sum(digits[-length:]) < int(num):
    digits.append(sum(digits[-length:]))

if digits[-1] == int(num):
    print("Keith Number")
else:
    print("Not Keith Number")