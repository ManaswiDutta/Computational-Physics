import numpy as np
import matplotlib.pyplot as plt
import numpy.polynomial.polynomial as poly

x=np.array(np.linspace(0.5,13,26)) 
y=np.array([-36,-34,-33,-32,-33,-34,-36,-37,-39,-40,-41,-42,-41,-40,-38,-37,-35,-34,-33,-32,-33,-33,-35,-36,-38,-39]) 
coefs = poly.polyfit(x, y, 8)
y_fit = poly.polyval(x, coefs)
plt.plot(x, y, 'x', label='Data Points')
plt.plot(x, y_fit, label='Quadratic Fit')
plt.title('Quadratic Fit', size=18)
plt.xlabel('Reflector Distance (cm)', size=16)
plt.ylabel('Power (dBm)', size=16)
plt.legend()
plt.show()
# print(len(x))
# print(len(y))