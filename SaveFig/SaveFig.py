import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(10, 5))

x = [1, 2, 3, 4, 5]
y = [10, 15, 20, 25, 30]

ax[0].plot(x, y, color='red')
ax[0].set_title('Line Plot')

ax[1].bar(x, y, color='blue')
ax[1].set_title('Bar Chart')

fig.suptitle('Comparison of Line and Bar Graph')

plt.tight_layout()

plt.savefig('Graph.png', dpi=300, bbox_inches='tight')

plt.show()