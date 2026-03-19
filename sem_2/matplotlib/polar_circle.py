import matplotlib.pyplot as plt 
import numpy as np 
plt.axes(projection='polar') 
r=2 
rads=np.arange(0,2*np.pi,0.01) 
for rad in rads: 
    plt.polar(rad,r,'g.') 
plt.show() 