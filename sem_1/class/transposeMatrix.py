I = int (input("Enter number of rows: "))
J = int (input("Enter number of columns: "))

c = [[int(input("Enter element: ")) for y in range(J)]for x in range(I)]

print("Original Matrix:")
for row in c:
    print(row)

t = [[c[j][i] for j in range(I)] for i in range(J)]

print("Transposed Matrix:")
for row in t:
    print(row)
    