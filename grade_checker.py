
# Ask the user to enter a numeric grade
grade = float(input("Enter your numeric grade (0-100): "))

# Determine the letter grade using if-elif-else
if 90 <= grade <= 100:
    letter_grade = "A"
elif 80 <= grade < 90:
    letter_grade = "B"
elif 70 <= grade < 80:
    letter_grade = "C"
elif 60 <= grade < 70:
    letter_grade = "D"
else:
    letter_grade = "F"

# Print the letter grade
print("Your grade is:", letter_grade)

# Use a conditional expression to display a final message
message = "Congratulations! You passed!" if letter_grade in ["A", "B", "C"] else "Keep trying! You can improve your grade!"

print(message)
