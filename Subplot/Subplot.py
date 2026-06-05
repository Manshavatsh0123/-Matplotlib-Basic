import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[10,15,20,25,30]

plt.subplot(1,2,1) # 1 row,2 column,1st subplot
plt.plot(x,y)
plt.title('Line Chart')

plt.subplot(1,2,2) # 1 row,2 column,2st subplot
plt.bar(x,y)
plt.title('Bar Chart')


plt.tight_layout()
plt.show()
