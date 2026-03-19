def f(x):
    return x**2 - 3*x + 2

# Open a file to write the table
with open("function_values.txt", "w") as file:
    file.write("   x\t|\tf(x)\n")
    file.write("------------------------\n")

    for x in range(-10, 11):
        file.write(f"{x}\t|\t{f(x)}\n")

print("Values written to function_values.txt")
