# Exam Score Analyzer

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

# Input student details
name = input("Enter student name: ")
num_subjects = int(input("Enter number of subjects: "))

marks = []
total_marks = 0

for i in range(num_subjects):
    mark = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)
    total_marks += mark

# Calculations
percentage = total_marks / num_subjects
grade = calculate_grade(percentage)

# Pass/Fail condition
if percentage >= 40:
    result = "PASS"
else:
    result = "FAIL"

# Output
print("\n--- Exam Score Analysis ---")
print("Student Name:", name)
print("Total Marks:", total_marks)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
