# hw2.py
# Student Grade Calculator
print("===== Student Grade Calculator =====")
name = input("Enter your name: ")
math = float(input("Enter your Math score: "))
khmer = float(input("Enter your khmer score: "))
english = float(input("Enter your English score: "))
# Calculate average
average = (math + khmer + english) / 3
# Determine grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
elif average >= 50:
    grade = "E"
else:
    grade = "F"
# Display report
print("\n===== Student Report =====")
print(f"Name: {name}")
print(f"Math: {math}")
print(f"Science: {khmer}")
print(f"English: {english}")
print(f"Average Score: {average:.2f}")
print(f"Grade: {grade}")
