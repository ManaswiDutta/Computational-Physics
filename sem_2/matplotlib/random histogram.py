import matplotlib.pyplot as plt 
import numpy as np 



x = np.random.randint(1000, size=9999)
print(x)

plt.hist(x,1000)
plt.show()
