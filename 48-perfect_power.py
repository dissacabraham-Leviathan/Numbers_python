num = int(input("Enter number: "))
perfect_power = False

for a in range(2, int(num**0.5)+1):
    power = a
    while power <= num:
        power *= a
        if power == num:
            perfect_power = True
            break
    if perfect_power:
        break

if perfect_power:
    print("Perfect Power")
else:
    print("Not Perfect Power")