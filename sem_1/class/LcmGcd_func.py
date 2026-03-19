m = int(input('Enter the bigger number: '))
n = int(input('Enter the smaller number: '))

def gcd(a, b):
    r=a%b
    while r!=0:
        a,b=b,r
        r=a%b
    return b

def lcm(a, b):
    return (a*b)//gcd(a, b)

print(f"The GCD of {m} and {n} is: {gcd(m, n)}")
print(f"The LCM of {m} and {n} is: {lcm(m, n)}")