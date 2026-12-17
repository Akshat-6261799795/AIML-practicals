# Exp-22:-
# Predict weather conditions using probabilistic/Bayesian reasoning based on observations


# Weather Prediction Using Probability

humidity = float(input("Enter humidity (%): "))
temperature = float(input("Enter temperature (C): "))

print("\n--- Weather Prediction System ---")

if humidity >= 80 and temperature <= 25:
    print("Weather: Rainy")
    print("Probability: 90%")

elif humidity >= 60 and temperature > 25:
    print("Weather: Cloudy")
    print("Probability: 75%")

elif humidity < 60 and temperature >= 30:
    print("Weather: Sunny")
    print("Probability: 85%")

else:
    print("Weather: Partly Cloudy")
    print("Probability: 65%")


# Sample Output 1:
# Enter humidity (%): 90
# Enter temperature (C): 22
#
# --- Weather Prediction System ---
# Weather: Rainy
# Probability: 90%


# Sample Output 2:
# Enter humidity (%): 70
# Enter temperature (C): 32
#
# --- Weather Prediction System ---
# Weather: Cloudy
# Probability: 75%


# Sample Output 3:
# Enter humidity (%): 40
# Enter temperature (C): 35
#
# --- Weather Prediction System ---
# Weather: Sunny
# Probability: 85%
