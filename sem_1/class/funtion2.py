def f(y, z):
    return y**2 + z**2 - 2*y*z + 4*y - 3*z + 5

y = float(input("Enter value of y: "))
z = float(input("Enter value of z: "))

result = f(y, z)
print("Value of f(y, z) =", result)
