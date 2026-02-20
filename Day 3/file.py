import pandas as pd
df = pd.read_csv("Students Social Media Addiction.csv")
print(df.head(5))
print(df.tail(2))
print(df.info())
print(df.describe())
print(df["Age"]) 
print(df.loc[0])
print(df[df["Age"] > 20])
print(df.sort_values("Age"))
print(df.isnull())
print(df.isnull().sum())
               

   


