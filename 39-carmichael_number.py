def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter number: "))

if not is_prime(num):
    for a in range(2, num):
        if pow(a, num-1, num) != 1:
            print("Not Carmichael")
            break
    else:
        print("Carmichael Number")
else:
    print("Not Carmichael")