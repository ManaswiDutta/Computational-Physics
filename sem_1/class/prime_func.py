m=int(input('Enter the number: '))
def prime(n):
    import sys
    for i in range(2,n):
        if n%i==0:
            return'Not Prime'
            sys.exit()
    return 'Prime'
print(prime(m))