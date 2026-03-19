a = int(input("Enter coefficient a: "))
b = int(input("Enter coefficient b: "))
c = int(input("Enter coefficient c: "))

d = b**2 - 4*a*c

if d > 0:
    print("**Roots are real and different**")
    root1 = (-b + d**0.5) / (2*a)
    root2 = (-b - d**0.5) / (2*a)
    print("Root 1:", root1)
    print("Root 2:", root2)
elif d == 0:
    print("**Roots are real and same**")
    root = -b / (2*a)
    print("Root:", root)
else:
    print("**Roots are complex and different**")
    real_part = -b / (2*a)
    imag_part = (-d)**0.5 / (2*a)
    print(f"Root 1: {real_part} + {imag_part}i")
    print(f"Root 2: {real_part} - {imag_part}i")