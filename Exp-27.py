# Exp-27:-
# Predict examination outcomes using attendance and internal assessment data


# Student Exam Performance Prediction

attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal assessment marks (out of 100): "))

print("\n--- Student Performance Prediction ---")

if attendance >= 75 and marks >= 40:
    print("Prediction: Pass")
    print("Performance: Good")

elif attendance >= 60 and marks >= 30:
    print("Prediction: Pass")
    print("Performance: Average")

else:
    print("Prediction: Fail")
    print("Performance: Needs Improvement")


# Sample Output 1:
# Enter attendance percentage: 90
# Enter internal assessment marks (out of 100): 85
#
# --- Student Performance Prediction ---
# Prediction: Pass
# Performance: Good


# Sample Output 2:
# Enter attendance percentage: 70
# Enter internal assessment marks (out of 100): 35
#
# --- Student Performance Prediction ---
# Prediction: Pass
# Performance: Average


# Sample Output 3:
# Enter attendance percentage: 50
# Enter internal assessment marks (out of 100): 20
#
# --- Student Performance Prediction ---
# Prediction: Fail
# Performance: Needs Improvement
