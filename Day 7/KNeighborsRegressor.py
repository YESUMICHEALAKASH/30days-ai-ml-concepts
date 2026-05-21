import pandas as pd
from sklearn.neighbors import KNeighborsRegressor

# Load data
df = pd.read_csv("linear.csv")

# Input and Output
X = df[["hours"]]   # 2D
y = df["marks"]     # 1D

# Create KNN model (k = 3)
model = KNeighborsRegressor(n_neighbors=3)

# Train model
model.fit(X, y)

# Predict for 6 hours
result = model.predict([[6]])

print("Predicted Marks:", result[0])