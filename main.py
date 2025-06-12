from colorama import Fore, Style, init
import joblib
import pandas as pd

init(autoreset=True)

model = joblib.load("./random_forest_model.pkl")

def get_input(prompt, min_val=0.0):
    while True:
        try:
            val = float(input(Fore.CYAN + prompt))
            if val < min_val:
                print(Fore.YELLOW + f"Value must be ≥ {min_val}")
            else:
                return val
        except ValueError:
            print(Fore.RED + "Invalid input. Please enter a number.")

print(Fore.MAGENTA + Style.BRIGHT + "\n📦 Shipping Cost Estimator\n")

weight = get_input("Enter package weight (kg): ")
length = get_input("Enter package length (cm): ")
width = get_input("Enter package width (cm): ")
height = get_input("Enter package height (cm): ")
distance = get_input("Enter shipping distance (km): ")

while True:
    speed_input = input(Fore.CYAN + "Shipping speed (standard/express): ").strip().lower()
    if speed_input in ["standard", "express"]:
        speed = 1 if speed_input == "express" else 0
        break
    else:
        print(Fore.RED + "Please type 'standard' or 'express'.")

volumetric_weight = (length * width * height) / 5000

chargeable_weight = max(weight, volumetric_weight)

feature_names = ['weight_kg', 'length_cm', 'width_cm', 'height_cm', 'distance_km', 'shipping_speed', 'volumetric_weight', 'chargeable_weight']

features = pd.DataFrame([[weight, length, width, height, volumetric_weight, chargeable_weight, distance, speed]], columns=feature_names)

predicted_price = model.predict(features)[0]

print(Fore.GREEN + Style.BRIGHT + f"\n💰 Estimated Shipping Cost: ${predicted_price:.2f}\n")
