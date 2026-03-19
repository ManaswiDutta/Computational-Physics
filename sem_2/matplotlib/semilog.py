import matplotlib.pyplot as plt 
import numpy as np 

x = np.arange(1,10)
y = np.array([1,8,27,64,125,216,343,512,729])

print(x)
print(y)


plt.subplot(221)
plt.title("Normal Distribution")
plt.plot(x, y)

plt.subplot(222)
plt.title("log x")
plt.semilogx(x, y)

plt.subplot(223)
plt.title("log y")
plt.semilogy(x, y)

plt.subplot(224)
plt.title("both log x and log y")
plt.loglog(x, y)

plt.show()