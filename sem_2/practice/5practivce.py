import matplotlib.pyplot as plt
import numpy as np

def f(y):
    y = 2.5*y*(1-y)
    return y

x = []
# a = np.random.random()
a = 0.000000001
x.append(a)
print(a)
for i in range(30):
    a = f(a)
    x.append(a)

plt.scatter(range(len(x)), x)
plt.plot(range(len(x)), x)
for i, yv in enumerate(x):
    plt.annotate(f"{yv:.3f}", (i, yv), textcoords="offset points", xytext=(5,5), fontsize=8)
plt.show()