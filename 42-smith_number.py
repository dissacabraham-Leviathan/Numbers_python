def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def digit_sum(n):
    return sum(int(d) for d in str(n))

num = int(input("Enter number: "))

if is_prime(num):
    print("Not Smith Number (Prime)")
else:
    temp = num
    factor_sum = 0
    i = 2
    while i <= temp:
        while temp % i == 0:
            factor_sum += digit_sum(i)
            temp //= i
        i += 1

    if digit_sum(num) == factor_sum:
        print("Smith Number")
    else:
        print("Not Smith Number")