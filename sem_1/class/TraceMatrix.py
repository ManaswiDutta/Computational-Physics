print("Enter number of rows:")
I = int(input())

print("Enter number of columns:")
J = int(input())

# Taking matrix input from the user
c = []
print("\nEnter matrix elements row by row:")

for i in range(I):
    row = []
    for j in range(J):
        value = float(input(f"Enter element at position [{i+1}][{j+1}]: "))
        row.append(value)
    c.append(row)

print("\nOriginal Matrix:")
for row in c:
    print(row)

# Trace (only valid for square matrices)
t = 0
if I == J:
    for x in range(I):
        t += c[x][x]
    print("Trace of the matrix is:", t)
else:
    print("Trace is not defined for non-square matrices!")
