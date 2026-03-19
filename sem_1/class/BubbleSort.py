L=[-9, 0, 5, 7, -1, 0, 1]
n = len(L)
print("original :" , L , "\n")
for w in range(n):
    print("\nPass no." , w+1 )
    for x in range(n-w-1):  
        if L[x]>L[x+1]:
            L[x],L[x+1]=L[x+1],L[x]
        print("switch no." , x ,":",L )

    

print("Final : " ,L)