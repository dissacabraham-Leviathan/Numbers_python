num = int(input("Enter number: "))
cube_root = round(num ** (1/3))

if cube_root**3 == num:
    print("Perfect Cube")
else:
    print("Not a Perfect Cube")