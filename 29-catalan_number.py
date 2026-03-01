import math

def catalan(n):
    return math.factorial(2*n) // (math.factorial(n+1)*math.factorial(n))

num = int(input("Enter a number: "))
found = False

for i in range(10):
    if catalan(i) == num:
        found = True
        break

if found:
    print("Catalan Number")
else:
    print("Not a Catalan Number")