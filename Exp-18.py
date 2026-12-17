# Exp-18:-
# Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules


# Rule-Based Expert System for Car Fault Diagnosis

print("=== Car Fault Diagnosis Expert System ===")

battery = input("Is the battery dead? (yes/no): ").lower()
starting = input("Does the engine start? (yes/no): ").lower()
noise = input("Is there unusual noise? (yes/no): ").lower()
smoke = input("Is there smoke from the exhaust? (yes/no): ").lower()

print("\n--- Diagnosis Result ---")

# IF-THEN Production Rules
if battery == "yes":
    print("Fault: Weak or dead battery")
    print("Solution: Charge or replace the battery.")

elif starting == "no":
    print("Fault: Starting system problem")
    print("Solution: Check the starter motor and ignition system.")

elif noise == "yes":
    print("Fault: Engine or mechanical problem")
    print("Solution: Inspect engine components.")

elif smoke == "yes":
    print("Fault: Possible engine or fuel system problem")
    print("Solution: Check engine oil and fuel system.")

else:
    print("Fault: No major problem detected.")
    print("Solution: Consult a mechanic if the issue continues.")

# Sample Output 1:
# === Car Fault Diagnosis Expert System ===
# Is the battery dead? (yes/no): yes
# Does the engine start? (yes/no): no
# Is there unusual noise? (yes/no): no
# Is there smoke from the exhaust? (yes/no): no

# --- Diagnosis Result ---
# Fault: Weak or dead battery
# Solution: Charge or replace the battery.

# Sample Output 2:
# === Car Fault Diagnosis Expert System ===
# Is the battery dead? (yes/no): no
# Does the engine start? (yes/no): no
# Is there unusual noise? (yes/no): no
# Is there smoke from the exhaust? (yes/no): no

# --- Diagnosis Result ---
# Fault: Starting system problem
# Solution: Check the starter motor and ignition system.

# Sample Output 3:
# === Car Fault Diagnosis Expert System ===
# Is the battery dead? (yes/no): no
# Does the engine start? (yes/no): yes
# Is there unusual noise? (yes/no): yes
# Is there smoke from the exhaust? (yes/no): no

# --- Diagnosis Result ---
# Fault: Engine or mechanical problem
# Solution: Inspect engine components.
