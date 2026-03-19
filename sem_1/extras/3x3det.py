print("Enter elements of 3x3 matrix:")

a = [[int(input(f"Enter element [{i+1},{j+1}]: ")) for j in range(3)] for i in range(3)]

print("Matrix is:")
for row in a:
    print(row)

det = (a[0][0] * ((a[1][1] * a[2][2]) - (a[1][2] * a[2][1]))) \
    - (a[0][1] * ((a[1][0] * a[2][2]) - (a[1][2] * a[2][0]))) \
    + (a[0][2] * ((a[1][0] * a[2][1]) - (a[1][1] * a[2][0])))

print("Determinant is:", det)
