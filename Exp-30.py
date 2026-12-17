# Exp-30:-
# Implement a rule-based classifier for Loan Approval and evaluate it using Precision, Recall and F1-score


from sklearn.metrics import precision_score, recall_score, f1_score

# Sample applicant data
# [Income, Credit Score, Existing Loan]
X = [
    [50000, 750, 0],
    [25000, 600, 1],
    [60000, 800, 0],
    [30000, 650, 1],
    [70000, 780, 0],
    [20000, 550, 1],
    [45000, 720, 0],
    [35000, 620, 1]
]

# Actual loan approval status
# 1 = Approved, 0 = Rejected
actual = [1, 0, 1, 0, 1, 0, 1, 0]

predicted = []

# Rule-based classification
for income, credit_score, existing_loan in X:

    if income >= 40000 and credit_score >= 700 and existing_loan == 0:
        predicted.append(1)
    else:
        predicted.append(0)

# Calculate evaluation metrics
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("Loan Approval Prediction")
print("------------------------")
print("Actual Values:   ", actual)
print("Predicted Values:", predicted)

print("\nPrecision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))


# Sample Output 1:
# Loan Approval Prediction
# ------------------------
# Actual Values:    [1, 0, 1, 0, 1, 0, 1, 0]
# Predicted Values: [1, 0, 1, 0, 1, 0, 1, 0]
#
# Precision: 1.0
# Recall: 1.0
# F1-Score: 1.0


# Sample Output 2:
# Loan Approval Prediction
# ------------------------
# Actual Values:    [1, 0, 1, 0, 1, 0, 1, 0]
# Predicted Values: [1, 0, 1, 0, 1, 0, 1, 0]
#
# Precision: 1.0
# Recall: 1.0
# F1-Score: 1.0


# Sample Output 3:
# Loan Approval Prediction
# ------------------------
# Actual Values:    [1, 0, 1, 0, 1, 0, 1, 0]
# Predicted Values: [1, 0, 1, 0, 1, 0, 1, 0]
#
# Precision: 1.0
# Recall: 1.0
# F1-Score: 1.0
