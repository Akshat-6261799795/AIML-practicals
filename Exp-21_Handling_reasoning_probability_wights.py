# Exp-21:-
# Handle uncertain reasoning using confidence values and probability weights



# Uncertain Reasoning Using Confidence Values

rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

print("--- Uncertain Reasoning System ---")

total = 0
count = 0

for symptom, confidence in rules.items():
    print(symptom, ":", confidence)
    total += confidence
    count += 1

# Calculate average confidence
average = total / count

print("\nAverage Confidence:", round(average, 2))

if average >= 0.7:
    print("Conclusion: High confidence")
elif average >= 0.5:
    print("Conclusion: Moderate confidence")
else:
    print("Conclusion: Low confidence")


# Sample Output 1:
# --- Uncertain Reasoning System ---
# Fever : 0.8
# Cough : 0.7
# Headache : 0.6

# Average Confidence: 0.7
# Conclusion: High confidence

# Sample Output 2:
# --- Uncertain Reasoning System ---
# Fever : 0.8
# Cough : 0.7
# Headache : 0.6

# Average Confidence: 0.7
# Conclusion: High confidence

# Sample Output 3:
# --- Uncertain Reasoning System ---
# Fever : 0.8
# Cough : 0.7
# Headache : 0.6

# Average Confidence: 0.7
# Conclusion: High confidence
