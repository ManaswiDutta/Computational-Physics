n = int(input("Enter a positive integer: "))
dec = n
binary = ""

while n > 0:
    rem = n%2
    binary = str(rem) + binary
    n = n//2

 
print("The binary representation of " , dec ," is: " ,binary)