import pandas as pd

df = pd.read_csv("Student_Mark.csv")

a= df[['Math','Physics','Chemistry']].mean()
b=df[['Math','Physics','Chemistry']].median()
c=df[['Math','Physics','Chemistry']].var()
e=df[['Math','Physics','Chemistry']].std()

a['Name'] = 'Mean'
b['Name'] = 'median'
c['Name'] = 'variance'
e['Name'] = 'std dev'

a1 = pd.DataFrame([a])
b1 = pd.DataFrame([b])
c1 = pd.DataFrame([c])
e1 = pd.DataFrame([e])

df = pd.concat([df, a1], ignore_index=True)
df = pd.concat([df, b1], ignore_index=True)
df = pd.concat([df, c1], ignore_index=True)
df = pd.concat([df, e1], ignore_index=True)

df.to_csv('0k.csv', index=False)



'''mport pandas as pd

# Load original CSV
df = pd.read_csv("Student_Mark.csv")

# List of statistics to add
stats = {
    'Mean': df[['Math','Physics','Chemistry']].mean(),
    'Median': df[['Math','Physics','Chemistry']].median(),
    'Variance': df[['Math','Physics','Chemistry']].var(),
    'Std Dev': df[['Math','Physics','Chemistry']].std()
}

# Convert each Series to DataFrame and add 'Name' column
stats_dfs = []
for name, series in stats.items():
    series['Name'] = name
    stats_dfs.append(pd.DataFrame([series]))

# Concatenate all stats rows with original DataFrame
df = pd.concat([df] + stats_dfs, ignore_index=True)

# Save updated CSV
df.to_csv('0k.csv', index=False)

print("CSV updated with all statistics!")'''
