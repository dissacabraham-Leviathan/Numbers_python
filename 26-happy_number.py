num = int(input("Enter a number: "))
seen = set()

while num != 1 and num not in seen:
    seen.add(num)
    num = sum(int(d)**2 for d in str(num))

if num == 1:
    print("Happy Number")
else:
    print("Not a Happy Number")