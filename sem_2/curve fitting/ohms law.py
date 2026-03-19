import numpy as np
import matplotlib.pyplot as plt
import numpy.polynomial.polynomial as poly

x = np.array(np.linspace(0.5, 5, 10)) 
y=np.array([6,12,19,25,31,38,44,50,56,62]) 
coefs = poly.polyfit(x, y, 2)
y_fit = poly.polyval(x, coefs)
plt.plot(x, y, '+', label='Data Points')
plt.plot(x, y_fit, label='Quadratic Fit')
plt.title('Quadratic Fit', size=18)
plt.xlabel('I(mA)', size=16)
plt.ylabel('V(V)', size=16)
plt.legend()
plt.show()