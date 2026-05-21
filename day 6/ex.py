import numpy as np
import pandas as pd


df=pd.read_csv('Students Marks.csv')
cov_math_physics = df['Math'].cov(df['Physics'])
print("Covariance (Math, Physics):", cov_math_physics)