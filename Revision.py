import pandas as pd
import matplotlib.pyplot as plt

# Sample Data
data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Marks": [85, 70, 90, 60, 75]
}

df = pd.DataFrame(data)

# 1. Bar Plot
plt.figure(figsize=(5,3))
plt.bar(df["Name"], df["Marks"])
plt.title("Bar Plot")
plt.show()

# 2. Line Plot
plt.figure(figsize=(5,3))
plt.plot(df["Name"], df["Marks"], marker="o")
plt.title("Line Plot")
plt.show()

# 3. Pie Chart
plt.figure(figsize=(5,5))
plt.pie(df["Marks"], labels=df["Name"], autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()

# 4. Scatter Plot
plt.figure(figsize=(5,3))
plt.scatter(df["Name"], df["Marks"])
plt.title("Scatter Plot")
plt.show()

# 5. Histogram
plt.figure(figsize=(5,3))
plt.hist(df["Marks"], bins=5)
plt.title("Histogram")
plt.show()

# 6. Area Plot
plt.figure(figsize=(5,3))
plt.fill_between(df["Name"], df["Marks"])
plt.title("Area Plot")
plt.show()

# 7. Horizontal Bar Plot
plt.figure(figsize=(5,3))
plt.barh(df["Name"], df["Marks"])
plt.title("Horizontal Bar Plot")
plt.show()

# 8. Subplots
fig, ax = plt.subplots(2, 2, figsize=(8, 6))

ax[0,0].bar(df["Name"], df["Marks"])
ax[0,0].set_title("Bar")

ax[0,1].plot(df["Name"], df["Marks"])
ax[0,1].set_title("Line")

ax[1,0].scatter(df["Name"], df["Marks"])
ax[1,0].set_title("Scatter")

ax[1,1].hist(df["Marks"])
ax[1,1].set_title("Histogram")

plt.tight_layout()
plt.show()