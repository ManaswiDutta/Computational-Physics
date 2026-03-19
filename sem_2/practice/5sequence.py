import numpy as np
import matplotlib.pyplot as plt

def f(n):
    return ((-1)**n)/n + np.sin((n*np.pi)/2)

# generate sequence values for n=1..40
n_max = 40
n = np.arange(1, n_max + 1)

# subsequences by residue modulo 4
n_4n    = n[n % 4 == 0]  # 4k
n_4n_1  = n[n % 4 == 3]  # 4k-1
n_4n_2  = n[n % 4 == 2]  # 4k-2
n_4n_3  = n[n % 4 == 1]  # 4k-3

y_4n   = f(n_4n)
y_4n_1 = f(n_4n_1)
y_4n_2 = f(n_4n_2)
y_4n_3 = f(n_4n_3)

plt.figure(figsize=(8,5))
plt.scatter(n_4n,   y_4n,   label='4n',    marker='o')
plt.plot(n_4n,   y_4n,   color='blue', linestyle='-', alpha=0.5)
plt.scatter(n_4n_1, y_4n_1, label='4n-1',  marker='s')
plt.plot(n_4n_1, y_4n_1, color='green', linestyle='-', alpha=0.5)
plt.scatter(n_4n_2, y_4n_2, label='4n-2',  marker='^')
plt.plot(n_4n_2, y_4n_2, color='orange', linestyle='-', alpha=0.5)
plt.scatter(n_4n_3, y_4n_3, label='4n-3',  marker='x')
plt.plot(n_4n_3, y_4n_3, color='red', linestyle='-', alpha=0.5)

plt.xlabel('n')
plt.ylabel('a_n')
plt.title('Sequence subsequences by residue mod 4')
plt.legend()
plt.grid(True)

# If you still want coordinates annotated, uncomment below (may clutter the plot):
# for xi, yi in zip(np.concatenate([n_4n,n_4n_1,n_4n_2,n_4n_3]),
#                   np.concatenate([y_4n,y_4n_1,y_4n_2,y_4n_3])):
#     plt.annotate(f"({xi:.0f}, {yi:.3f})", (xi, yi), textcoords="offset points", xytext=(5,5), fontsize=8)
plt.plot(np.arange(1, n_max + 1), f(np.arange(1, n_max + 1)), label='All terms', color='black', linestyle='--')
plt.show()