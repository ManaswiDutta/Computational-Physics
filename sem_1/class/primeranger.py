start = int(input("enter a starting range: "))
stop = int(input("enter a stopping range: "))

a = []

for n in range(start , stop+1):
    prime = 1
    for x in range(2,n):
        if n%x==0:
            prime = 0
    if prime == 1:
        a.append(n)

for number in a:
    if number == 1:
        a.pop(a.index(1))


if len(a)==0:
    print("No prime numbers in the given range")
else:
    print("The prime numbers in the given range are: ", a)