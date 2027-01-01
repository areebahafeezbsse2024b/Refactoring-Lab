STUDENT_NAME = "Ali"
OBTAINED_MARKS = 410
TOTAL_MARKS = 500

percentage = (OBTAINED_MARKS / TOTAL_MARKS) * 100

print(STUDENT_NAME, OBTAINED_MARKS, TOTAL_MARKS, percentage)

if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "F"

print(grade)
