import matplotlib.pyplot as plt 
import numpy as np 
plt.axes(projection='polar') 
p=1 
rads=np.arange(0,2*np.pi,0.01) 
for rad in rads: 
    r1=p/(1+0.25*np.cos(rad)) 
    plt.polar(rad,r1,'g.') 
    r2=p/(1+0.75*np.cos(rad)) 
    plt.polar(rad,r2,'b.') 
    plt.legend([r'$\epsilon=0.25$',r'$\epsilon=0.75$']) 
plt.show() 