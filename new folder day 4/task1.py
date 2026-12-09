import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

# 1. Bar Chart
avg = df.groupby("department")["salary"].mean()
plt.bar(avg.index, avg.values)
plt.title("Average Salary")
plt.xlabel("Department")
plt.ylabel("Salary")
for i, v in enumerate(avg.values):
    plt.text(i, v, round(v, 2), ha="center")
plt.savefig("bar_chart.png")
plt.show()

# 2. Histogram
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.savefig("histogram.png")
plt.show()

# 3. Scatter Plot
for d in df["department"].unique():
    data = df[df["department"] == d]
    plt.scatter(data["id"], data["salary"], label=d)
plt.title("ID vs Salary")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.show()

# 4. Line Chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.savefig("line_chart.png")
plt.show()