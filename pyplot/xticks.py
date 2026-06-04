import matplotlib.pyplot as plt

x=['Mon','Tue','Wed','Thus','Fri','Satur','Sun'] # x-axis
y=[10,20,7,40,10,50,20] # y-axis

# Plot show
plt.plot(
    x,
    y,
    color="green",
    linestyle="--",
    linewidth=2,
    marker="o",
    label="Sales"
)

plt.xlabel("Days")
plt.ylabel("Sales")

plt.title("Monthly Sales Data report")

plt.grid(color="grey",linestyle=":",linewidth=1)

plt.ylim(0,80)

plt.xticks(['Mon','Tue','Wed','Thus','Fri','Satur','Sun'],['M1','T2','W3','TH4','F5','S5','S6'])

plt.show()