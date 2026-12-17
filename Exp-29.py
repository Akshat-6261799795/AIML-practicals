# Exp-29:-
# Calculate the accuracy of a classifier using a confusion matrix


from sklearn.metrics import confusion_matrix, accuracy_score

# Actual and predicted values
actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]

# Calculate confusion matrix
tn, fp, fn, tp = confusion_matrix(actual, predicted).ravel()

# Calculate accuracy
accuracy = (tp + tn) / (tp + tn + fp + fn) * 100

print("Confusion Matrix:")
print(confusion_matrix(actual, predicted))

print("\nTrue Positive (TP):", tp)
print("True Negative (TN):", tn)
print("False Positive (FP):", fp)
print("False Negative (FN):", fn)

print("\nAccuracy:", round(accuracy, 2), "%")


# Sample Output 1:
# Confusion Matrix:
# [[4 1]
#  [1 4]]
#
# True Positive (TP): 4
# True Negative (TN): 4
# False Positive (FP): 1
# False Negative (FN): 1
#
# Accuracy: 80.0 %


# Sample Output 2:
# Confusion Matrix:
# [[4 1]
#  [1 4]]
#
# True Positive (TP): 4
# True Negative (TN): 4
# False Positive (FP): 1
# False Negative (FN): 1
#
# Accuracy: 80.0 %


# Sample Output 3:
# Confusion Matrix:
# [[4 1]
#  [1 4]]
#
# True Positive (TP): 4
# True Negative (TN): 4
# False Positive (FP): 1
# False Negative (FN): 1
#
# Accuracy: 80.0 %
