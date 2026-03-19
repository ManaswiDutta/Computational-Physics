def add_complex(c1, c2):
    return c1 + c2

def add_absolute(c1, c2):
    return abs(c1) + abs(c2)

print("Enter first complex number:")
a1 = float(input("Real part: "))
b1 = float(input("Imaginary part: "))
c1 = complex(a1, b1)

print("\nEnter second complex number:")
a2 = float(input("Real part: "))
b2 = float(input("Imaginary part: "))
c2 = complex(a2, b2)

sum_complex = add_complex(c1, c2)
sum_abs = add_absolute(c1, c2)

print("\nSum of the two complex numbers =", sum_complex)
print("Sum of their absolute values    =", sum_abs)
