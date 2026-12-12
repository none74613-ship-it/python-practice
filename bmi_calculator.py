def calculate_bmi(weight_kg, height_m):
    return weight_kg / (height_m * height_m)

weight = float(input("Weight (kg): "))
parts = input("Height (feet inches, e.g. 5 4): ").split()

feet = int(parts[0])
inches = int(parts[1]) if len(parts) > 1 else 0

height = (feet * 12 + inches) * 0.0254

bmi = calculate_bmi(weight, height)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print(f"BMI: {bmi:.2f}")
print(f"Category: {category}")