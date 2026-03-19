import numpy as np
import matplotlib.pyplot as plt
import time

start=time.time()
x = np.array(np.linspace(0.5, 5, 10)) 
y=np.array([6,12,19,25,31,38,44,50,56,62]) 
x_mean=np.mean(x)
y_mean=np.mean(y)

ssxx = np.sum([(i-x_mean)**2 for i in x ])
ssxy = np.sum([(i-x_mean)*(j-y_mean) for i,j in zip(x,y) ])

# print(ssxx)
# print(ssxy)

a1 = ssxy/ssxx
a0 = y_mean - a1*x_mean

print([a0,a1])

y_fit = [a0+a1*i for i in x]
end = time.time()

plt.scatter(x,y)
plt.plot(x,y_fit)
plt.title('I-V curve fitting')
plt.xlabel('Voltage(V)')
plt.ylabel('current(mA)')
print('time taken: ' , end-start , 's')
plt.show()

