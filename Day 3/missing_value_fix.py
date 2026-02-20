import pandas as pd
df=pd.read_csv('book.csv')

df = df.dropna(subset=['age'])
df.loc[len(df)] = [2,'Akash', 22,90]
df['mark'] = df['mark'].fillna(45)
df['age'] = df['age'].fillna(20)
df['name'] = df['name'].fillna('person')
df.loc[0,'mark']=67
df['result']="pass"
df.loc[len(df)] = [2,'Akash', 22,90]

df.to_csv('output.csv', index=False)


#it is working real world project  df.groupby("name").mean() only str