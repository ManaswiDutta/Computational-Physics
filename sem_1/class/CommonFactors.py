a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

if a > 0 and b > 0:
    common_factors = []
    for i in range(2, min(a, b) + 1 ):
        if a % i == 0 and b % i == 0:
            common_factors.append(i)


    if common_factors:
        print("Common factors of", a, "and", b, "are:", common_factors)
    else:
        print("There are no common factors for", a, "and", b)
     