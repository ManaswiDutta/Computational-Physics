n = int(input("enter:"))
for x in range(2,n):
    if n%x==0:
        res = "not prime"
        break
    res = "prime"

print(res)