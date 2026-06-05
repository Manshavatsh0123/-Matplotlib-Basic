import matplotlib.pyplot as plt

plt.scatter([1,2,3,4],[30,40,50,60],color='green',marker='^',label='Class A')
plt.scatter([1,2,3,4],[50,45,30,70],color='red',marker='^',label='Class B')

plt.xlabel('Houre studies')
plt.ylabel('Exam Score')
plt.title('Relationship between Student Time and Exam Score')

plt.legend()
plt.grid(True)

plt.show()