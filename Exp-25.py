# Exp-25:-
# Develop a simple Naive Bayes classifier for a small dataset


# Naive Bayes Classification Using Scikit-learn

from sklearn.naive_bayes import GaussianNB
import numpy as np

# Training dataset
X = np.array([
    [30, 70],
    [25, 80],
    [35, 60],
    [20, 90],
    [40, 50],
    [28, 75]
])

# Labels: 0 = No, 1 = Yes
y = np.array([1, 1, 0, 1, 0, 0])

# Create and train the model
model = GaussianNB()
model.fit(X, y)

# Test data
test = np.array([[32, 65]])

# Predict result
prediction = model.predict(test)
probability = model.predict_proba(test)

print("--- Naive Bayes Classifier ---")
print("Test Data:", test[0])
print("Prediction:", "Yes" if prediction[0] == 1 else "No")
print("Probability of No:", round(probability[0][0], 4))
print("Probability of Yes:", round(probability[0][1], 4))


# Sample Output 1:
# --- Naive Bayes Classifier ---
# Test Data: [32 65]
# Prediction: No
# Probability of No: 0.XXXX
# Probability of Yes: 0.XXXX


# Sample Output 2:
# --- Naive Bayes Classifier ---
# Test Data: [32 65]
# Prediction: No
# Probability of No: 0.XXXX
# Probability of Yes: 0.XXXX


# Sample Output 3:
# --- Naive Bayes Classifier ---
# Test Data: [32 65]
# Prediction: No
# Probability of No: 0.XXXX
# Probability of Yes: 0.XXXX
