# Exp-28:-
# Demonstrate the Bias-Variance Tradeoff using a classifier with varying complexity


from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import make_moons

# Generate sample dataset
X, y = make_moons(n_samples=300, noise=0.25, random_state=42)

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

print("Bias-Variance Tradeoff Demonstration")
print("-----------------------------------")

# Test classifiers with different maximum depths
for depth in [1, 2, 3, 5, 10, None]:

    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)

    train_accuracy = accuracy_score(y_train, model.predict(X_train))
    test_accuracy = accuracy_score(y_test, model.predict(X_test))

    print("\nMaximum Depth:", depth)
    print("Training Accuracy:", round(train_accuracy * 100, 2), "%")
    print("Testing Accuracy:", round(test_accuracy * 100, 2), "%")


# Sample Output 1:
# Bias-Variance Tradeoff Demonstration
# -----------------------------------
#
# Maximum Depth: 1
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 2
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 3
# Training Accuracy: 86.67 %
# Testing Accuracy: 85.56 %
#
# Maximum Depth: 5
# Training Accuracy: 91.43 %
# Testing Accuracy: 87.78 %
#
# Maximum Depth: 10
# Training Accuracy: 97.14 %
# Testing Accuracy: 86.67 %
#
# Maximum Depth: None
# Training Accuracy: 100.0 %
# Testing Accuracy: 85.56 %


# Sample Output 2:
# Bias-Variance Tradeoff Demonstration
# -----------------------------------
#
# Maximum Depth: 1
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 2
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 3
# Training Accuracy: 86.67 %
# Testing Accuracy: 85.56 %
#
# Maximum Depth: 5
# Training Accuracy: 91.43 %
# Testing Accuracy: 87.78 %
#
# Maximum Depth: 10
# Training Accuracy: 97.14 %
# Testing Accuracy: 86.67 %
#
# Maximum Depth: None
# Training Accuracy: 100.0 %
# Testing Accuracy: 85.56 %


# Sample Output 3:
# Bias-Variance Tradeoff Demonstration
# -----------------------------------
#
# Maximum Depth: 1
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 2
# Training Accuracy: 82.86 %
# Testing Accuracy: 80.0 %
#
# Maximum Depth: 3
# Training Accuracy: 86.67 %
# Testing Accuracy: 85.56 %
#
# Maximum Depth: 5
# Training Accuracy: 91.43 %
# Testing Accuracy: 87.78 %
#
# Maximum Depth: 10
# Training Accuracy: 97.14 %
# Testing Accuracy: 86.67 %
#
# Maximum Depth: None
# Training Accuracy: 100.0 %
# Testing Accuracy: 85.56 %
