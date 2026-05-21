import pandas as pd
from sklearn.linear_model import LinearRegression

# Load data
df = pd.read_csv("linear.csv")

# Input (X) and Output (y)
X = df[["hours"]]   # feature
y = df["marks"]     # target

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict
result = model.predict([[6]])

print("Predicted Marks:", result[0])