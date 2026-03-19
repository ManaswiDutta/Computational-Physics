def f(x): return 4-5*x**14
def h(x): return -14*x**13
x=float(input("Initial Point: ")) 
tol=float(input("Tolerance: ")) 
while abs(f(x))>=tol: 
    x=x-f(x)/h(x) 
    print(x) 
print("Root = ",x)