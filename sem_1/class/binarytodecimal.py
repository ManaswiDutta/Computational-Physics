binary =input("enter a binary: ")
b = binary
for digit in binary:
    if digit != "0" and digit != "1":
        print("Invalid binary number")
        break

else:
    decimal = 0
    binary = binary[::-1]
    for i in range(len(binary)):
        decimal += int(binary[i]) * (2 ** i)

print("The binary representation of " , b ," is: " ,decimal)