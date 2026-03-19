def f(y,z):
    return y**2 + z**2 - 2*y*z + 4*y + 3*z + 5

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print(f"The result of the polynomial function for {a} and {b} is: {f(a,b)}")