
# BMI Calculator and Interpretation

# Get weight and height from the user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Check if weight and height are valid
if weight <= 0 or height <= 0:
    print("Please enter a valid weight and height!")

else:
    # Calculate BMI
    bmi = weight / (height ** 2)

    # Classify BMI
    if bmi < 18.5:
        category = "Underweight"

    elif bmi < 25:
        category = "Normal weight"

    elif bmi < 30:
        category = "Overweight"

    else:
        category = "Obese"

    # Display the result
    print(f"\nYour BMI score is: {bmi:.2f}")
    print(f"Your weight category is: {category}")
