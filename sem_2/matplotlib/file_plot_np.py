import matplotlib.pyplot as plt 
import numpy as np 
f=np.loadtxt('test.txt') 
plt.plot(f[:,0],f[:,1]) 
plt.show() 