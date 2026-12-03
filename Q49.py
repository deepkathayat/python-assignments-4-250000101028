# Q49: Use a user-defined module for student marks calculation
import student_marks

marks = [88, 92, 79, 85, 91]
total = student_marks.calculate_total(marks)
pct = student_marks.calculate_percentage(marks)
grade = student_marks.get_grade(pct)

print("Marks:", marks)
print(f"Total: {total}, Percentage: {pct:.2f}%, Grade: {grade}")
