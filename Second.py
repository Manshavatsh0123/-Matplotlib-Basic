import matplotlib.pyplot as plt

x=['Mon','Tue','Wed','Thus','Fri','Satur','Sun'] # x-axis
y=[10,20,7,40,10,50,20] # y-axis

# Plot show
plt.plot(x,y)

# Title of graph
plt.title('Bakery Sales This week!')

# x and y axis label
plt.xlabel('Day of the week')
plt.ylabel('Sales per Day')

plt.show()