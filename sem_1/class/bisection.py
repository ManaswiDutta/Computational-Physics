import sys 

def f(x): 
    return x**3-6*x-5 

a=float(input("Lower limit: ")) 
b=float(input("Upper limit: ")) 
tol=float(input("Tolerence: ")) 

if f(a)*f(b)>0: 
    print("You have not assumed the right interval") 
    sys.exit() 
while abs(b-a)>=tol: 
    c=(a+b)*0.5 
    if f(c)==0: 
        print("Root = ",c) 
        break 
    if f(a)*f(c)<0: 
        b=c 
    else: 
        a=c 
print("Root = ",(a+b)*0.5)