import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def f(x,a,b):
    return a*np.exp(-b*x**2)
x = np.linspace(-1,1,100)
y = f(x,2,.5)
print('before', y)
noise = np.random.normal(scale=0.1, size=y.shape)
y = y + noise
print('after', y)
para,var = curve_fit(f,x,y)
plt.plot(x, f(x,2,.5), label='true')
plt.plot(x, f(x, para[0], para[1]), label='fit')
plt.legend()
plt.show()