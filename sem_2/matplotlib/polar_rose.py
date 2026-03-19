import matplotlib.pyplot as plt 
import numpy as np  
plt.axes(projection='polar') 
a=1 
n=5
rads=np.arange(0,2*np.pi,0.01) 
count=0
for rad in rads: 
    r=a*np.cos(n*rad) 
    plt.polar(rad,r,'g.') 
    count=count+1
    print(count)
plt.show() 