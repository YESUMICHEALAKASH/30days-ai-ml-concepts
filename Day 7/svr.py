import pandas as pd
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler

# Load data
df = pd.read_csv("linear.csv")

# Input and Output
X = df[["hours"]]   # 2D
y = df["marks"]     # 1D

# Scaling (important for SVR)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create SVR model
model = SVR(kernel="linear")

# Train model
model.fit(X_scaled, y)

# Predict for 6 hours
result = model.predict(scaler.transform([[6]]))

print("Predicted Marks:", result[0])