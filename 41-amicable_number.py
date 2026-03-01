def sum_div(n):
    return sum(i for i in range(1, n) if n % i == 0)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if sum_div(a) == b and sum_div(b) == a:
    print("Amicable Numbers")
else:
    print("Not Amicable")