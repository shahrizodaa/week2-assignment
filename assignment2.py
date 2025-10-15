#Required Inputs:

#Name
name = input("Enter your name:")
#Weight (kg),
weight = float(input("Enter your weight (kg):")) 
#height (m), 
height = float(input("Enter your height (m):"))
#age (years)
age = int(input("Enter your age (years):"))
#Gender (M/F)
gender = input("Enter your gender (M or F): ") 
#Sport type (1-3: 1=Endurance, 2=Strength, 3=Mixed)
sport = int(input("Enter sport type (1 = Endurance, 2 = Strength, 3 = Mixed):"))
#Training hours per week
training_hours = float(input("Enter weekly training hours: ")) 
#Protein intake (grams per day)
protein_intake = float(input("Enter daily protein intake (grams): ")) 
#Current body fat percentage
current_bf = float(input("Enter current body fat percentage: ")) 
#Target body fat percentage
target_bf = float(input("Enter target body fat percentage: "))


# --- Step 2: Calculate BMI ---
bmi = weight / (height ** 2)

# --- Step 3: Calculate BMR using boolean arithmetic ---
is_male = (gender.upper() == "M")
is_female = (gender.upper() == "F")

bmr_male = 88.362 + (13.397 * weight) + (4.799 * height * 100) - (5.677 * age)
bmr_female = 447.593 + (9.247 * weight) + (3.098 * height * 100) - (4.330 * age)

bmr = is_male * bmr_male + is_female * bmr_female

# --- Step 4: Sport multiplier and TDEE ---

multiplier = (sport == 1) * 1.8 + (sport == 2) * 1.9 + (sport == 3) * 2.0
tdee = bmr * multiplier

# --- Step 5: Lean body mass and fat mass ---

lean_body_mass = weight * (1 - current_bf / 100)
fat_mass = weight - lean_body_mass

# --- Step 6: Recommended protein and protein ratio ---

recommended_protein = lean_body_mass * protein_intake
protein_ratio = protein_intake / (lean_body_mass / weight)

# --- Step 7: Print results ---

print("\n--- RESULTS ---")
print(f"Name: {name}")
print(f"Lean body mass: {lean_body_mass:.2f} kg")
print(f"Fat mass: {fat_mass:.2f} kg")
print(f"Recommended protein intake: {recommended_protein:.2f} grams")
print(f"Protein ratio: {protein_ratio:.2f}")
print("Calculation complete")

