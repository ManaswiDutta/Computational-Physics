import matplotlib.pyplot as plt
import numpy as np

def update(x, y, r, a):
    x = r*x*(1-x) + a*x*y
    return max(0, x)


# aa = np.random.random()
# bb = np.random.random()
# r = max(aa,bb)
# f = min(aa,bb)
# aw = np.random.random()
# bw = np.random.random()
# a = max(aw,bw)*(-1)
# b = min(aw,bw)
# awa = np.random.random()
# bwb = np.random.random()
# x = max(awa,bwb)
# y = min(awa,bwb)
r = 0.891
f = 0.572
a = - 0.807
b = 0.074
x = 0.446
y = 0.180
rabbit=[x]
fox=[y]

print('Rabbit growth rate:', f"{r:.3f}")
print('Rabbit initial population:', f"{x:.3f}")
print('Rabbit danger rate:', f"{a:.3f}" , '\n')
print('Fox growth rate:', f"{f:.3f}")
print('Fox initial population:', f"{y:.3f}")
print('Fox benefit rate:', f"{b:.3f}")

for i in range(30):
    x = update(x, y, r, a)
    y = update(y, x, f, b)
    rabbit.append(x)
    fox.append(y)

plt.scatter(range(len(rabbit)), rabbit, label='Rabbit')
plt.scatter(range(len(fox)), fox, label='Fox')
plt.plot(range(len(rabbit)), rabbit)
plt.plot(range(len(fox)), fox)
for i, yv in enumerate(rabbit):
    if i%5 == 0:
        plt.annotate(f"{yv:.3f}", (i, yv), textcoords="offset points", xytext=(5,5), fontsize=8)
for i, yv in enumerate(fox):
    if i%5 == 0:
        plt.annotate(f"{yv:.3f}", (i, yv), textcoords="offset points", xytext=(5,5), fontsize=8)
plt.legend()
plt.show()