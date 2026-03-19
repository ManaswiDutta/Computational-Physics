import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(1,11,10)
print(x)
y = (1+(1/x))**x
print(y)
plt.plot(x, y)
plt.show()