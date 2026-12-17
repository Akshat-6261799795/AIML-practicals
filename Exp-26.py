# Exp-26:-
# Apply Min-Max Scaling and Standardization techniques to numerical data


# Data Normalization Using Scikit-learn

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Create dataset
data = {
    'Age': [20, 25, 30, 35, 40],
    'Salary': [20000, 30000, 40000, 50000, 60000]
}

df = pd.DataFrame(data)

print("--- Original Data ---")
print(df)

# Min-Max Scaling
minmax = MinMaxScaler()
minmax_data = minmax.fit_transform(df)

print("\n--- Min-Max Scaling ---")
print(pd.DataFrame(minmax_data, columns=df.columns).round(2))

# Standardization
standard = StandardScaler()
standard_data = standard.fit_transform(df)

print("\n--- Standardization ---")
print(pd.DataFrame(standard_data, columns=df.columns).round(2))


# Sample Output 1:
# --- Original Data ---
#    Age  Salary
# 0   20   20000
# 1   25   30000
# 2   30   40000
# 3   35   50000
# 4   40   60000
#
# --- Min-Max Scaling ---
#     Age  Salary
# 0  0.00    0.00
# 1  0.25    0.25
# 2  0.50    0.50
# 3  0.75    0.75
# 4  1.00    1.00
#
# --- Standardization ---
#     Age  Salary
# 0 -1.41   -1.41
# 1 -0.71   -0.71
# 2  0.00    0.00
# 3  0.71    0.71
# 4  1.41    1.41


# Sample Output 2:
# --- Original Data ---
#    Age  Salary
# 0   20   20000
# 1   25   30000
# 2   30   40000
# 3   35   50000
# 4   40   60000
#
# --- Min-Max Scaling ---
#     Age  Salary
# 0  0.00    0.00
# 1  0.25    0.25
# 2  0.50    0.50
# 3  0.75    0.75
# 4  1.00    1.00
#
# --- Standardization ---
#     Age  Salary
# 0 -1.41   -1.41
# 1 -0.71   -0.71
# 2  0.00    0.00
# 3  0.71    0.71
# 4  1.41    1.41


# Sample Output 3:
# --- Original Data ---
#    Age  Salary
# 0   20   20000
# 1   25   30000
# 2   30   40000
# 3   35   50000
# 4   40   60000
#
# --- Min-Max Scaling ---
#     Age  Salary
# 0  0.00    0.00
# 1  0.25    0.25
# 2  0.50    0.50
# 3  0.75    0.75
# 4  1.00    1.00
#
# --- Standardization ---
#     Age  Salary
# 0 -1.41   -1.41
# 1 -0.71   -0.71
# 2  0.00    0.00
# 3  0.71    0.71
# 4  1.41    1.41
