import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 10)
y = np.array([1, 8, 27, 64, 125, 216, 343, 512, 729])

fig, axs = plt.subplots(2, 2, figsize=(10, 8))
axs = axs.flatten()

def add_label(ax, text):
	ax.text(
		0.02,
		0.95,
		text,
		transform=ax.transAxes,
		ha='left',
		va='top',
		fontsize=10,
		bbox=dict(facecolor='white', alpha=0.75, edgecolor='none'),
	)

#Linear
ax = axs[0]
ax.plot(x, y, marker='x')
ax.set_title('Linear')
add_label(ax, 'Normal Distribution')

#semilogx (log x)
ax = axs[1]
ax.semilogx(x, y, marker='*')
ax.set_title('log x')
add_label(ax, 'log x')

# semilogy (log y)
ax = axs[2]
ax.semilogy(x, y, marker='p')
ax.set_title('log y')
add_label(ax, 'log y')

# loglog (both)
ax = axs[3]
ax.loglog(x, y, marker='8')
ax.set_title('both log x and log y')
add_label(ax, 'log-log')

plt.tight_layout()
plt.show()