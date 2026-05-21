import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Load data
df = pd.read_csv("linear.csv")

# Input and Output
X = df[["hours"]]   # 2D feature
y = df["marks"]     # 1D target

# Create Random Forest model
model = RandomForestRegressor(n_estimators=10, random_state=0)

# Train model
model.fit(X, y)

# Predict marks for 6 hours
result = model.predict([[6]])

print("Predicted Marks:", result[0])