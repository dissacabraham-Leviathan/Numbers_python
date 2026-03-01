num = int(input("Enter number: "))
temp = num
i = 2
powerful = True

while i * i <= temp:
    count = 0
    while temp % i == 0:
        count += 1
        temp //= i
    if count == 1:
        powerful = False
        break
    i += 1

if temp > 1:
    powerful = False

if powerful:
    print("Powerful Number")
else:
    print("Not Powerful Number")