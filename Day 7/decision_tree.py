import pandas as pd
from sklearn.tree import DecisionTreeRegressor

# Load data
df = pd.read_csv("linear.csv")

# Input and Output
X = df[["hours"]]   # 2D
y = df["marks"]     # 1D

# Create Decision Tree model
model = DecisionTreeRegressor(random_state=0)

# Train model
model.fit(X, y)

# Predict
result = model.predict([[6]])

print("Predicted Marks:", result[0])