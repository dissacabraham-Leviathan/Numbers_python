from itertools import combinations

num = int(input("Enter number: "))

divisors = [i for i in range(1, num) if num % i == 0]

if sum(divisors) <= num:
    print("Not Weird Number")
else:
    found = False
    for r in range(1, len(divisors)+1):
        for combo in combinations(divisors, r):
            if sum(combo) == num:
                found = True
                break
        if found:
            break

    if not found:
        print("Weird Number")
    else:
        print("Not Weird Number")