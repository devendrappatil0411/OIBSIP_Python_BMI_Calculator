
print("===== BMI CALCULATOR =====")

name = input("Enter your name: ")

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in cm: "))

height_m = height / 100

bmi = weight / (height_m * height_m)

print("\n===== BMI RESULT =====")
print("Name:", name)
print("Your BMI is:", round(bmi, 2))

if bmi < 18.5:
    print("Category: Underweight")

elif bmi < 25:
    print("Category: Normal weight")

elif bmi < 30:
    print("Category: Overweight")

else:
    print("Category: Obese")

print("\nThank you for using BMI Calculator!")
