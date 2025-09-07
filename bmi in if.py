height = float(input("Enter your height"))
weight = float(input("Enter your weight"))

height1 = (height * height)
bmi = (weight / height1)

if bmi >= 18.5:
    print("Normal wight")
elif bmi >= 25:
    print("Over weight")
else:
    print("Under weight")