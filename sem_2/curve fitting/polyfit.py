import numpy as np
import matplotlib.pyplot as plt
import numpy.polynomial.polynomial as poly

x=np.array([0,10,20,30,40,50,60,70,80,90]) 
y=np.array([76,92,106,123,132,151,179,203,227,249]) 
coefs = poly.polyfit(x, y, 2)
y_fit = poly.polyval(x, coefs)
plt.plot(x, y, 'o', label='Data Points')
plt.plot(x, y_fit, label='Quadratic Fit')
plt.title('Quadratic Fit', size=18)
plt.xlabel('x', size=16)
plt.ylabel('y', size=16)
plt.legend()
plt.show()