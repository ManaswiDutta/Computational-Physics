import matplotlib.pyplot as plt 
import numpy as np 
plt.axes(projection='polar') 
p=1 
e=0.7
rads=np.arange(0,2*np.pi,0.01) 
for rad in rads: 
    r=p/(1+e*np.cos(rad)) 
    plt.polar(rad,r,'g.') 
plt.show()