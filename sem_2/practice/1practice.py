import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return (np.sin(x))

x = np.linspace(-10,10,100)

plt.plot(x,f(x))
plt.show()