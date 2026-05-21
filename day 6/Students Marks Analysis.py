import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Students Marks.csv")
print(df)

print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
x=450
df["Result"] = np.where(df["Marks"] >=x, "Pass", "Fail")
print(df)

asign=["green" if mark >= x else "red" for mark in df["Marks"]]
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.bar(df["Student"], df["Marks"],color=asign)
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")


plt.subplot(1, 2, 2)
df["Result"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Pass vs Fail")
plt.tight_layout()
plt.show()