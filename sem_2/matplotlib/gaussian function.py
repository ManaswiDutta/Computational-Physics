import matplotlib.pyplot as plt 
import numpy as np 

def gaussian(x, mu, sigma):
    return (1/(sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

# sd = float(input("Enter the standard deviation: "))
# mn = float(input("Enter the mean: "))

mn=0
sd=100

x = np.random.normal(mn, sd, 1000)

plt.hist(x,100)
plt.show()
