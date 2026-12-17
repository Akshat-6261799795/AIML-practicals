# Exp 17:-
# Create a Legal Eligibility Checker using rule-based reasoning


# Legal Eligibility Checker

age = int(input("Enter your age: "))
citizen = input("Are you an Indian citizen? (yes/no): ").lower()
license = input("Do you have a driving license? (yes/no): ").lower()

print("\n--- Eligibility Results ---")

# Voting Eligibility
if age >= 18 and citizen == "yes":
    print("Voting: Eligible")
else:
    print("Voting: Not Eligible")

# Driving Eligibility
if age >= 18 and license == "yes":
    print("Driving: Eligible")
else:
    print("Driving: Not Eligible")

# Employment Eligibility
if age >= 18:
    print("Employment: Eligible")
else:
    print("Employment: Not Eligible")


# Sample Output 1:
# Enter your age: 20
# Are you an Indian citizen? (yes/no): yes
# Do you have a driving license? (yes/no): yes

# --- Eligibility Results ---
# Voting: Eligible
# Driving: Eligible
# Employment: Eligible


# Sample Output 2:
# Enter your age: 16
# Are you an Indian citizen? (yes/no): yes
# Do you have a driving license? (yes/no): no

# --- Eligibility Results ---
# Voting: Not Eligible
# Driving: Not Eligible
# Employment: Not Eligible


# Sample Output 3:
# Enter your age: 22
# Are you an Indian citizen? (yes/no): no
# Do you have a driving license? (yes/no): no

# --- Eligibility Results ---
# Voting: Not Eligible
# Driving: Not Eligible
# Employment: Eligible
