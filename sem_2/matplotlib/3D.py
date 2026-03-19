import numpy as np 
import matplotlib.pyplot as plt 
from mpl_toolkits import mplot3d 
x=np.linspace(-10,10,100) 
y=np.linspace(-10,10,100) 
X,Y=np.meshgrid(x,y) 
Z=np.sin(X)+ np.cos(Y)
fig=plt.figure() 
ax=plt.axes(projection='3d') 
ax.contour3D(X,Y,Z,100,cmap = "binary") 
plt.show()