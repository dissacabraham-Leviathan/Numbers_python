def generator(n):
    return n + sum(int(d) for d in str(n))

num = int(input("Enter number: "))
found = False

for i in range(1, num):
    if generator(i) == num:
        found = True
        break

if found:
    print("Not Self Number")
else:
    print("Self Number")