def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter number: "))

if str(num) == str(num)[::-1] and is_prime(num):
    print("Palindromic Prime")
else:
    print("Not Palindromic Prime")