a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

if a > 0 and b > 0:
    common_factors = []
    for i in range(1, min(a, b) + 1 ):
        if a % i == 0 and b % i == 0:
            common_factors.append(i)

    print("GCD of", a, "and", b, "is:", max(common_factors))
else:
    print("Invalid Inpout")

    
print("LCM of", a, "and", b, "is:", int(a*b /  max(common_factors)))
