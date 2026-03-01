def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if abs(a - b) == 2 and is_prime(a) and is_prime(b):
    print("Twin Primes")
else:
    print("Not Twin Primes")