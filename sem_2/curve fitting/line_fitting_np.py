import numpy as np
import matplotlib.pyplot as plt
import time

start=time.time()
x=np.array([1.0,2.3,3.1,4.8,5.6,6.3]) 
y=np.array([2.6,2.8,3.1,4.7,5.1,5.3]) 
x_mean=np.mean(x)
y_mean=np.mean(y)

ssxx = np.sum([(i-x_mean)**2 for i in x ])
ssxy = np.sum([(i-x_mean)*(j-y_mean) for i,j in zip(x,y) ])

print(ssxx)
print(ssxy)

a1 = ssxy/ssxx
a0 = y_mean - a1*x_mean

y_fit = [a0+a1*i for i in x]
end = time.time()

plt.scatter(x,y)
plt.plot(x,y_fit)
print('time taken: ' , end-start , 's')
plt.show()

