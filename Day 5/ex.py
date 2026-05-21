import pandas as pd

data = {
    'Name': ['Alice','Bob','Charlie','David','Eva'],
    'Passed_Math': [1, 0, 1, 0, 1],
    'Passed_Physics': [1, 1, 1, 0, 1]
}
df = pd.DataFrame(data)

# P(Passed Math | Passed Physics)
passed_both = df[(df['Passed_Math'] == 1) & (df['Passed_Physics'] == 1)].shape[0]
passed_physics = df[df['Passed_Physics'] == 1].shape[0]

conditional_prob = passed_both / passed_physics
print("P(Passed Math | Passed Physics):", conditional_prob)