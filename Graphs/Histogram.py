import matplotlib.pyplot as plt

scores=[45,67,89,43,25,67,98,56,54,98]

plt.hist(scores,bins=5,color="Green",edgecolor="black")

plt.hist('Score Range')
plt.xlabel('Number of Students')
plt.ylabel('Score Distribution')

plt.show()