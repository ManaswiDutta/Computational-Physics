import matplotlib.pyplot as plt
import time

start = time.time()
x = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
y = [6, 12, 19, 25, 31, 38, 44, 50, 56, 62]
n = len(x)
x_mean = sum(x)/n
y_mean = sum(y)/n

ssxx = sum([(i-x_mean)**2 for i in x ])
ssxy = sum([(i-x_mean)*(j-y_mean) for i,j in zip(x,y)])

# print(ssxx)
# print(ssxy)

a1 = ssxy/ssxx
a0 = y_mean - a1*x_mean

y_fit=[a0+a1*i for i in x]
end = time.time()

plt.scatter(x,y)
plt.plot(x,y_fit)
plt.title('I-V curve fitting')
plt.xlabel('Voltage(V)')
plt.ylabel('current(mA)')
print('time taken: ' , end-start , 's')
plt.show()