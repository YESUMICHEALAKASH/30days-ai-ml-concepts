import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = np.array(["A", "B", "C", "D", "E"])
marks = np.array([78, 85, 62, 90, 70])

df = pd.DataFrame({
    "Student": students,
    "Marks": marks
})

print(df)

print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

df["Result"] = np.where(df["Marks"] >= 75, "Pass", "Fail")
print(df)

plt.figure(figsize=(10,4))

plt.subplot(1, 2, 1)
plt.bar(df["Student"], df["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")


plt.subplot(1, 2, 2)
df["Result"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Pass vs Fail")
plt.ylabel("")
plt.show() 