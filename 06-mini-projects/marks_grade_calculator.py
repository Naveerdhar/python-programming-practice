"""
Marks / Grade Calculator
Total, percentage and grade from subject marks.
Example: Input: 85 90 78 92 88 -> Percentage 86.6, Grade A
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

marks = list(map(float, input("Enter marks of 5 subjects: ").split()))
total = sum(marks)
percentage = total / len(marks)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("Total =", total)
print("Percentage =", round(percentage, 2))
print("Grade =", grade)
