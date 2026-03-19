print("Enter elements of 3x3 matrix:")

a = []  # matrix

for i in range(3):
    row = []
    for j in range(3):
        value = float(input(f"Enter element at position [{i+1}][{j+1}]: "))
        row.append(value)
    a.append(row)

print("\nMatrix is:")
for row in a:
    print(row)

det = (
    a[0][0] * ((a[1][1] * a[2][2]) - (a[1][2] * a[2][1]))
    - a[0][1] * ((a[1][0] * a[2][2]) - (a[1][2] * a[2][0]))
    + a[0][2] * ((a[1][0] * a[2][1]) - (a[1][1] * a[2][0]))
)

print("\nDeterminant is:", det)
