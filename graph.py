import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/Salary_Data.csv")

plt.figure(figsize=(8,5))
plt.scatter(df["YearsExperience"], df["Salary"])
plt.title("Salary vs Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.grid(True)

plt.savefig("output/salary_graph.png")
plt.show()