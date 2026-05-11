# GuessAreaRectangleYourName

# 1. Ask the user for the length
# We use float() in case the user wants to use decimals (like 5.5)
length = float(input("Enter the length of the rectangle: "))

# 2. Ask the user for the width
width = float(input("Enter the width of the rectangle: "))

# Calculate the actual area
correct_area = length * width

# 3. Ask the user to guess the area
user_guess = float(input("What do you think the area is? "))

# 4. Tell them if they got it right
if user_guess == correct_area:
    print("Correct! High five! ✋")
else:
    # 5. Tell them they were wrong and show the correct answer
    print("Not quite.")
    print(f"The correct area was {correct_area} (because {length} x {width} = {correct_area}).")