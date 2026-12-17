# Exp-19:-
# Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario


# Bayes' Theorem for Medical Diagnosis

# Input probabilities
p_disease = float(input("Enter probability of disease: "))
p_positive = float(input("Enter probability of positive test given disease: "))
p_false = float(input("Enter probability of positive test without disease: "))

# Calculate total probability of positive test
p_test = (p_positive * p_disease) + (p_false * (1 - p_disease))

# Calculate posterior probability using Bayes' Theorem
p_posterior = (p_positive * p_disease) / p_test

print("\n--- Bayes' Theorem Results ---")
print("Probability of positive test:", round(p_test, 4))
print("Posterior probability of disease:", round(p_posterior, 4))
print("Posterior probability in percentage:", round(p_posterior * 100, 2), "%")

Sample Output 1:
Enter probability of disease: 0.2
Enter probability of positive test given disease: 0.9
Enter probability of positive test without disease: 0.1

--- Bayes' Theorem Results ---
Probability of positive test: 0.26
Posterior probability of disease: 0.6923
Posterior probability in percentage: 69.23 %

Sample Output 2:
Enter probability of disease: 0.1
Enter probability of positive test given disease: 0.8
Enter probability of positive test without disease: 0.2

--- Bayes' Theorem Results ---
Probability of positive test: 0.26
Posterior probability of disease: 0.3077
Posterior probability in percentage: 30.77 %


Sample Output 3:
Enter probability of disease: 0.5
Enter probability of positive test given disease: 0.9
Enter probability of positive test without disease: 0.1

--- Bayes' Theorem Results ---
Probability of positive test: 0.5
Posterior probability of disease: 0.9
Posterior probability in percentage: 90.0 %
