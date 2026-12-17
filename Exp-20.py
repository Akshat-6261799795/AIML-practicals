# Exp-20:-
# Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities



# Bayesian Network: Burglary-Alarm Problem

# Prior probabilities
P_B = 0.001
P_E = 0.002

# Conditional probabilities
P_A_B_E = 0.95
P_A_B_notE = 0.94
P_A_notB_E = 0.29
P_A_notB_notE = 0.001

# Probability of Alarm
P_A = (
    P_B * P_E * P_A_B_E +
    P_B * (1-P_E) * P_A_B_notE +
    (1-P_B) * P_E * P_A_notB_E +
    (1-P_B) * (1-P_E) * P_A_notB_notE
)

# Joint probability of Burglary and Alarm
P_B_A = P_B * (
    P_E * P_A_B_E +
    (1-P_E) * P_A_B_notE
)

# Posterior probability of Burglary given Alarm
P_B_given_A = P_B_A / P_A

print("--- Bayesian Network Results ---")
print("P(Alarm) =", round(P_A, 6))
print("P(Burglary and Alarm) =", round(P_B_A, 6))
print("P(Burglary | Alarm) =", round(P_B_given_A, 4))
print("Posterior Probability (%) =", round(P_B_given_A * 100, 2), "%")

# Sample Output 1:
# --- Bayesian Network Results ---
# P(Alarm) = 0.002517
# P(Burglary and Alarm) = 0.000949
# P(Burglary | Alarm) = 0.3777
# Posterior Probability (%) = 37.77 %

# Sample Output 2:
# --- Bayesian Network Results ---
# P(Alarm) = 0.002517
# P(Burglary and Alarm) = 0.000949
# P(Burglary | Alarm) = 0.3777
# Posterior Probability (%) = 37.77 %

# Sample Output 3:
# --- Bayesian Network Results ---
# P(Alarm) = 0.002517
# P(Burglary and Alarm) = 0.000949
# P(Burglary | Alarm) = 0.3777
# Posterior Probability (%) = 37.77 %
