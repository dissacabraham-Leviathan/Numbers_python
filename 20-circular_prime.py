def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num = input("Enter a number: ")
flag = True

for i in range(len(num)):
    rotation = int(num[i:] + num[:i])
    if not is_prime(rotation):
        flag = False
        break

if flag:
    print("Circular Prime")
else:
    print("Not a Circular Prime")