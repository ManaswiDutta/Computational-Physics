n = int(input("Enter a positive integer: "))
if n < 0 :
    print("invalid input!!!")
else:
    for x in range(2,n):
        if n%x==0:
            print("Not Prime")
            break
    else:
        print("Prime")
