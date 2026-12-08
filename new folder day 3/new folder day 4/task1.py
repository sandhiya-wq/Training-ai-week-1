import pandas as pd 
import matplotlib.pyplot as plt 
from pathlib import Path 

# Load employees.csv 
df = pd.read_csv(Path(__file__).parent / "employees.csv")

 # 1. BAR CHART - Average salary per department 
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5)) 
bars = plt.bar(avg_salary.index, 
        avg_salary.values)
 
plt.title("Average Salary per Department") 
plt.xlabel("Department") 
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.2f") 
plt.tight_layout() 
plt.savefig("bar_chart.png") 
plt.close() 

#requirement 2
import pandas as pd 
import matplotlib.pyplot as plt 
df = pd.read_csv("employees.csv") 
plt.figure(figsize=(8, 5)) 
plt.hist(df["salary"], bins=5, edgecolor="black") 
plt.title("Salary Distribution") 
plt.xlabel("Salary") 
plt.ylabel("Frequency") 
plt.savefig("histogram.png") 
plt.show()


#requirement 3

import pandas as pd 
import matplotlib.pyplot as plt 
df = pd.read_csv("employees.csv") 
plt.figure(figsize=(8, 5)) 
for dept in df["department"].unique(): data = df[df["department"] == dept] 
plt.scatter( data["age"], data["salary"], label=dept ) 
plt.title("Age vs Salary by Department") 
plt.xlabel("Age") 
plt.ylabel("Salary") 
plt.legend() 
plt.savefig("scatter_plot.png") 
plt.show()

#requirement 4

import matplotlib.pyplot as plt 
#Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"] 
sales = [12, 15, 14, 18, 22, 25] 
# Create line chart
plt.figure(figsize=(8, 5)) 
plt.plot(months, sales, marker="o") 
# Add title and labels 
plt.title("Monthly Sales") 
plt.xlabel("Month") 
plt.ylabel("Sales")
# Save chart as PNG 
plt.savefig("line_chart.png") 
#Display chart 
plt.show()